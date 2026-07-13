from __future__ import annotations

import json
import sqlite3
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path

from .models import Record


class DuplicateRecordError(Exception):
    """Raised when a record conflicts with an existing unique database value."""


class JsonCloudDatabase:
    """Small JSON-backed database adapter used to model cloud storage."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_text("[]", encoding="utf-8")

    def load_records(self) -> list[Record]:
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ValueError(f"Database file is not valid JSON: {self.path}") from exc

        if not isinstance(data, list):
            raise ValueError("Database root must be a JSON array")
        return data

    def append_record(self, record: Record) -> None:
        records = self.load_records()
        records.append(record)
        self.path.write_text(
            json.dumps(records, indent=2, sort_keys=True),
            encoding="utf-8",
        )


class SQLiteCloudDatabase:
    """SQLite-backed database adapter with the same interface as JsonCloudDatabase."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.initialize()

    def initialize(self) -> None:
        with closing(self._connect()) as connection:
            with connection:
                connection.execute(
                    """
                    CREATE TABLE IF NOT EXISTS records (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        public_id TEXT NOT NULL UNIQUE,
                        name TEXT NOT NULL,
                        email TEXT NOT NULL,
                        phone TEXT NOT NULL,
                        address TEXT NOT NULL,
                        fingerprint TEXT NOT NULL UNIQUE,
                        created_at TEXT NOT NULL,
                        updated_at TEXT NOT NULL
                    )
                    """
                )
                connection.execute(
                    """
                    CREATE TABLE IF NOT EXISTS activity (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        status TEXT NOT NULL,
                        message TEXT NOT NULL,
                        similarity REAL NOT NULL DEFAULT 0,
                        record_name TEXT,
                        created_at TEXT NOT NULL
                    )
                    """
                )

    def load_records(self) -> list[Record]:
        with closing(self._connect()) as connection:
            rows = connection.execute(
                """
                SELECT id, public_id, name, email, phone, address, fingerprint,
                       created_at, updated_at
                FROM records
                ORDER BY created_at DESC
                """
            ).fetchall()
        return [self._row_to_record(row) for row in rows]

    def public_id_exists(self, public_id: str, exclude_record_id: int | None = None) -> bool:
        sql = "SELECT 1 FROM records WHERE public_id = ?"
        params: tuple[object, ...] = (public_id,)
        if exclude_record_id is not None:
            sql += " AND id != ?"
            params = (public_id, exclude_record_id)

        with closing(self._connect()) as connection:
            row = connection.execute(sql, params).fetchone()
        return row is not None

    def append_record(self, record: Record) -> None:
        if self.public_id_exists(record["id"]):
            raise DuplicateRecordError("Duplicate record detected. The record already exists.")

        now = self._now()
        with closing(self._connect()) as connection:
            try:
                connection.execute(
                    """
                    INSERT INTO records (
                        public_id, name, email, phone, address, fingerprint,
                        created_at, updated_at
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        record["id"],
                        record["name"],
                        record["email"],
                        record["phone"],
                        record["address"],
                        record["_fingerprint"],
                        now,
                        now,
                    ),
                )
                connection.commit()
            except sqlite3.IntegrityError as exc:
                connection.rollback()
                raise DuplicateRecordError(
                    "Duplicate record detected. The record already exists."
                ) from exc

    def get_record(self, record_id: int) -> Record | None:
        with closing(self._connect()) as connection:
            row = connection.execute(
                """
                SELECT id, public_id, name, email, phone, address, fingerprint,
                       created_at, updated_at
                FROM records
                WHERE id = ?
                """,
                (record_id,),
            ).fetchone()
        return self._row_to_record(row) if row else None

    def search_records(self, query: str = "", page: int = 1, per_page: int = 8) -> tuple[list[Record], int]:
        search = f"%{query.strip()}%"
        offset = max(page - 1, 0) * per_page
        where = ""
        params: tuple[object, ...] = ()
        if query.strip():
            where = "WHERE name LIKE ? OR email LIKE ? OR phone LIKE ? OR address LIKE ?"
            params = (search, search, search, search)

        with closing(self._connect()) as connection:
            total = connection.execute(
                f"SELECT COUNT(*) FROM records {where}",
                params,
            ).fetchone()[0]
            rows = connection.execute(
                f"""
                SELECT id, public_id, name, email, phone, address, fingerprint,
                       created_at, updated_at
                FROM records
                {where}
                ORDER BY created_at DESC
                LIMIT ? OFFSET ?
                """,
                (*params, per_page, offset),
            ).fetchall()
        return [self._row_to_record(row) for row in rows], total

    def update_record(self, record_id: int, record: Record) -> None:
        now = self._now()
        with closing(self._connect()) as connection:
            try:
                connection.execute(
                    """
                    UPDATE records
                    SET name = ?, email = ?, phone = ?, address = ?,
                        fingerprint = ?, updated_at = ?
                    WHERE id = ?
                    """,
                    (
                        record["name"],
                        record["email"],
                        record["phone"],
                        record["address"],
                        record["_fingerprint"],
                        now,
                        record_id,
                    ),
                )
                connection.commit()
            except sqlite3.IntegrityError as exc:
                connection.rollback()
                raise DuplicateRecordError(
                    "Duplicate record detected. The record already exists."
                ) from exc

    def delete_record(self, record_id: int) -> None:
        with closing(self._connect()) as connection:
            with connection:
                connection.execute("DELETE FROM records WHERE id = ?", (record_id,))

    def dashboard_metrics(self) -> dict[str, int]:
        with closing(self._connect()) as connection:
            total_records = connection.execute("SELECT COUNT(*) FROM records").fetchone()[0]
            duplicates = connection.execute(
                "SELECT COUNT(*) FROM activity WHERE status = 'redundant'"
            ).fetchone()[0]
            false_positives = connection.execute(
                "SELECT COUNT(*) FROM activity WHERE status = 'false_positive'"
            ).fetchone()[0]
        return {
            "total_records": total_records,
            "duplicate_records": duplicates,
            "unique_records": total_records,
            "false_positives": false_positives,
        }

    def recent_activity(self, limit: int = 6) -> list[Record]:
        with closing(self._connect()) as connection:
            rows = connection.execute(
                """
                SELECT status, message, similarity, record_name, created_at
                FROM activity
                ORDER BY created_at DESC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()
        return [dict(row) for row in rows]

    def log_activity(
        self,
        status: str,
        message: str,
        record_name: str | None = None,
        similarity: float = 0.0,
    ) -> None:
        with closing(self._connect()) as connection:
            try:
                connection.execute(
                    """
                    INSERT INTO activity (status, message, similarity, record_name, created_at)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (status, message, similarity, record_name, self._now()),
                )
                connection.commit()
            except sqlite3.IntegrityError:
                connection.rollback()
                raise

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.path)
        connection.row_factory = sqlite3.Row
        return connection

    @staticmethod
    def _now() -> str:
        return datetime.now(timezone.utc).isoformat()

    @staticmethod
    def _row_to_record(row: sqlite3.Row) -> Record:
        return {
            "db_id": row["id"],
            "id": row["public_id"],
            "name": row["name"],
            "email": row["email"],
            "phone": row["phone"],
            "address": row["address"],
            "_fingerprint": row["fingerprint"],
            "created_at": row["created_at"],
            "updated_at": row["updated_at"],
        }
