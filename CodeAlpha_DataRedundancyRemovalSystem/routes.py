from __future__ import annotations

import math
import re
import secrets
import sqlite3

from flask import (
    Blueprint,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)

from data_redundancy.classifier import RedundancyRemovalSystem
from data_redundancy.database import DuplicateRecordError, SQLiteCloudDatabase

try:
    from sqlalchemy.exc import IntegrityError as SQLAlchemyIntegrityError
except ImportError:
    SQLAlchemyIntegrityError = None


bp = Blueprint("main", __name__)


def get_database() -> SQLiteCloudDatabase:
    return SQLiteCloudDatabase(current_app.config["DATABASE_PATH"])


def get_system(database: SQLiteCloudDatabase | None = None) -> RedundancyRemovalSystem:
    return RedundancyRemovalSystem(
        database=database or get_database(),
        required_fields=("id", "name", "email", "phone", "address"),
    )


@bp.route("/")
def index():
    database = get_database()
    return render_template(
        "index.html",
        metrics=database.dashboard_metrics(),
        activities=database.recent_activity(),
    )


@bp.route("/records/new", methods=["GET", "POST"])
def add_record():
    database = get_database()

    if request.method == "POST":
        if not _consume_form_token(request.form.get("form_token", "")):
            flash("This form was already submitted. Please review the latest result.", "warning")
            return redirect(url_for("main.records"))

        incoming = _record_from_form()
        errors = _validate_form(incoming)
        if errors:
            for error in errors:
                flash(error, "danger")
            session["form_token"] = secrets.token_urlsafe(24)
            return render_template("add_record.html", record=incoming, form_token=session["form_token"])

        if database.public_id_exists(incoming["id"]):
            return _duplicate_add_response(database, incoming)

        system = get_system(database)
        try:
            result = system.validate_and_insert(incoming)
        except _integrity_errors() as exc:
            return _duplicate_add_response(database, incoming, exc)

        database.log_activity(
            result.status,
            result.message,
            record_name=incoming.get("name"),
            similarity=result.similarity,
        )
        session["last_result"] = _serialize_result(result)
        return redirect(url_for("main.result"))

    form_token = _ensure_form_token()
    return render_template("add_record.html", record={}, form_token=form_token)


@bp.route("/result")
def result():
    payload = session.get("last_result")
    if not payload:
        flash("Add a record first to view a duplicate detection result.", "info")
        return redirect(url_for("main.add_record"))
    return render_template("result.html", result=payload)


@bp.route("/records")
def records():
    database = get_database()
    query = request.args.get("q", "").strip()
    page = max(request.args.get("page", default=1, type=int), 1)
    per_page = current_app.config["RECORDS_PER_PAGE"]
    items, total = database.search_records(query=query, page=page, per_page=per_page)
    total_pages = max(math.ceil(total / per_page), 1)
    return render_template(
        "records.html",
        records=items,
        query=query,
        page=page,
        total=total,
        total_pages=total_pages,
    )


@bp.route("/records/<int:record_id>")
def record_detail(record_id: int):
    record = get_database().get_record(record_id)
    if not record:
        flash("Record not found.", "danger")
        return redirect(url_for("main.records"))
    return render_template("records.html", records=[record], query="", page=1, total=1, total_pages=1, detail=record)


@bp.route("/records/<int:record_id>/edit", methods=["GET", "POST"])
def edit_record(record_id: int):
    database = get_database()
    existing = database.get_record(record_id)
    if not existing:
        flash("Record not found.", "danger")
        return redirect(url_for("main.records"))

    if request.method == "POST":
        incoming = _record_from_form(public_id=existing["id"])
        errors = _validate_form(incoming)
        if errors:
            for error in errors:
                flash(error, "danger")
            return render_template("add_record.html", record=incoming, edit_mode=True, record_id=record_id)

        system = get_system(database)
        comparison_records = [
            record for record in database.load_records() if record["db_id"] != record_id
        ]
        check = system.classify(incoming, comparison_records)
        if check.status == "redundant":
            session["last_result"] = _serialize_result(check)
            database.log_activity(check.status, "Edit blocked: duplicate record detected.", incoming["name"], check.similarity)
            return redirect(url_for("main.result"))

        incoming["_fingerprint"] = system.fingerprint(incoming)
        try:
            database.update_record(record_id, incoming)
        except _integrity_errors() as exc:
            flash("Duplicate record detected. The record already exists.", "danger")
            database.log_activity(
                "redundant",
                "Duplicate record detected. The record already exists.",
                incoming.get("name"),
            )
            return render_template(
                "add_record.html",
                record=incoming,
                edit_mode=True,
                record_id=record_id,
            )

        database.log_activity("unique", "Record updated after validation.", incoming["name"])
        flash("Record updated successfully.", "success")
        return redirect(url_for("main.records"))

    return render_template("add_record.html", record=existing, edit_mode=True, record_id=record_id)


@bp.route("/records/<int:record_id>/delete", methods=["POST"])
def delete_record(record_id: int):
    database = get_database()
    record = database.get_record(record_id)
    if not record:
        flash("Record not found.", "danger")
    else:
        database.delete_record(record_id)
        database.log_activity("deleted", "Record deleted from database.", record["name"])
        flash("Record deleted successfully.", "success")
    return redirect(url_for("main.records"))


@bp.route("/about")
def about():
    return render_template("about.html")


def _ensure_form_token() -> str:
    session["form_token"] = secrets.token_urlsafe(24)
    return session["form_token"]


def _consume_form_token(submitted_token: str) -> bool:
    expected_token = session.pop("form_token", None)
    return bool(expected_token and secrets.compare_digest(expected_token, submitted_token))


def _record_from_form(public_id: str | None = None) -> dict[str, str]:
    email = request.form.get("email", "").strip().lower()
    return {
        "id": public_id or email,
        "name": request.form.get("name", "").strip(),
        "email": email,
        "phone": request.form.get("phone", "").strip(),
        "address": request.form.get("address", "").strip(),
    }


def _validate_form(record: dict[str, str]) -> list[str]:
    errors: list[str] = []
    if len(record["name"]) < 2:
        errors.append("Name must contain at least 2 characters.")
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", record["email"]):
        errors.append("Enter a valid email address.")
    if not re.fullmatch(r"[0-9+()\-\s]{7,20}", record["phone"]):
        errors.append("Enter a valid phone number.")
    if len(record["address"]) < 5:
        errors.append("Address must contain at least 5 characters.")
    return errors


def _duplicate_add_response(
    database: SQLiteCloudDatabase,
    incoming: dict[str, str],
    exception: Exception | None = None,
):
    flash("Duplicate record detected. The record already exists.", "danger")
    database.log_activity(
        "redundant",
        "Duplicate record detected. The record already exists.",
        incoming.get("name"),
    )
    session["form_token"] = secrets.token_urlsafe(24)
    return render_template(
        "add_record.html",
        record=incoming,
        form_token=session["form_token"],
    )


def _integrity_errors() -> tuple[type[Exception], ...]:
    errors: tuple[type[Exception], ...] = (
        sqlite3.IntegrityError,
        DuplicateRecordError,
    )
    if SQLAlchemyIntegrityError is not None:
        errors = (*errors, SQLAlchemyIntegrityError)
    return errors


def _serialize_result(result) -> dict[str, object]:
    return {
        "status": result.status,
        "message": result.message,
        "incoming": result.incoming,
        "matched_record": result.matched_record,
        "similarity": round(result.similarity * 100, 2),
        "timestamp": result.timestamp,
    }
