from __future__ import annotations

import hashlib
import json
import re
from difflib import SequenceMatcher
from typing import Iterable

from .database import JsonCloudDatabase
from .models import Record, ValidationResult


class RedundancyRemovalSystem:
    def __init__(
        self,
        database: JsonCloudDatabase,
        required_fields: Iterable[str],
        duplicate_threshold: float = 0.92,
        false_positive_threshold: float = 0.70,
    ) -> None:
        self.database = database
        self.required_fields = tuple(required_fields)
        self.duplicate_threshold = duplicate_threshold
        self.false_positive_threshold = false_positive_threshold

    def validate_and_insert(self, incoming: Record) -> ValidationResult:
        validation_error = self._validate_required_fields(incoming)
        if validation_error:
            return ValidationResult(
                status="invalid",
                message=validation_error,
                incoming=incoming,
            )

        result = self.classify(incoming, self.database.load_records())
        if result.accepted:
            verified = dict(incoming)
            verified["_fingerprint"] = self.fingerprint(incoming)
            self.database.append_record(verified)
            return ValidationResult(
                status="unique",
                message="Record verified and appended to database.",
                incoming=verified,
            )
        return result

    def classify(self, incoming: Record, existing_records: list[Record]) -> ValidationResult:
        incoming_fingerprint = self.fingerprint(incoming)
        best_match: Record | None = None
        best_similarity = 0.0

        for existing in existing_records:
            stored_fingerprint = existing.get("_fingerprint")
            if stored_fingerprint == incoming_fingerprint:
                return ValidationResult(
                    status="redundant",
                    message="Exact duplicate detected by fingerprint.",
                    incoming=incoming,
                    matched_record=existing,
                    similarity=1.0,
                )

            similarity = self.similarity(incoming, existing)
            if similarity > best_similarity:
                best_similarity = similarity
                best_match = existing

        if best_similarity >= self.duplicate_threshold:
            return ValidationResult(
                status="redundant",
                message="Likely duplicate detected by similarity score.",
                incoming=incoming,
                matched_record=best_match,
                similarity=best_similarity,
            )

        if best_similarity >= self.false_positive_threshold:
            return ValidationResult(
                status="false_positive",
                message="Similar record found, but differences are significant.",
                incoming=incoming,
                matched_record=best_match,
                similarity=best_similarity,
            )

        return ValidationResult(
            status="unique",
            message="No redundant match found.",
            incoming=incoming,
            similarity=best_similarity,
        )

    def _validate_required_fields(self, record: Record) -> str | None:
        missing = [
            field
            for field in self.required_fields
            if field not in record or record[field] in (None, "")
        ]
        if missing:
            return f"Missing required field(s): {', '.join(missing)}"
        return None

    @classmethod
    def fingerprint(cls, record: Record) -> str:
        comparable = {
            key: cls._normalize(value)
            for key, value in record.items()
            if not key.startswith("_")
        }
        payload = json.dumps(comparable, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()

    @classmethod
    def similarity(cls, left: Record, right: Record) -> float:
        keys = sorted((set(left) | set(right)) - {"_fingerprint"})
        if not keys:
            return 0.0

        scores: list[float] = []
        for key in keys:
            left_value = cls._normalize(left.get(key))
            right_value = cls._normalize(right.get(key))
            if left_value == right_value:
                scores.append(1.0)
            elif not left_value or not right_value:
                scores.append(0.0)
            else:
                scores.append(SequenceMatcher(None, left_value, right_value).ratio())
        return sum(scores) / len(scores)

    @staticmethod
    def _normalize(value: object) -> str:
        if value is None:
            return ""
        normalized = str(value).strip().lower()
        return re.sub(r"\s+", " ", normalized)

