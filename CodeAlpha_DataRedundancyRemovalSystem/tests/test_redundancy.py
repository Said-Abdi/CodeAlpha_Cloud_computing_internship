from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from data_redundancy.classifier import RedundancyRemovalSystem
from data_redundancy.database import JsonCloudDatabase


class RedundancyRemovalSystemTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "cloud_database.json"
        self.database = JsonCloudDatabase(self.db_path)
        self.system = RedundancyRemovalSystem(
            database=self.database,
            required_fields=("id", "name", "email"),
        )

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_appends_unique_record(self) -> None:
        result = self.system.validate_and_insert(
            {"id": "001", "name": "Alice Johnson", "email": "alice@example.com"}
        )

        self.assertEqual(result.status, "unique")
        self.assertEqual(len(self.database.load_records()), 1)

    def test_prevents_exact_duplicate(self) -> None:
        record = {"id": "001", "name": "Alice Johnson", "email": "alice@example.com"}
        self.system.validate_and_insert(record)
        result = self.system.validate_and_insert(record)

        self.assertEqual(result.status, "redundant")
        self.assertEqual(len(self.database.load_records()), 1)

    def test_prevents_normalized_duplicate(self) -> None:
        self.system.validate_and_insert(
            {"id": "001", "name": "Alice Johnson", "email": "alice@example.com"}
        )
        result = self.system.validate_and_insert(
            {"id": "001", "name": " alice   johnson ", "email": "ALICE@example.com"}
        )

        self.assertEqual(result.status, "redundant")
        self.assertEqual(len(self.database.load_records()), 1)

    def test_classifies_similar_record_as_false_positive(self) -> None:
        self.system.validate_and_insert(
            {"id": "001", "name": "Alice Johnson", "email": "alice@example.com"}
        )
        result = self.system.validate_and_insert(
            {"id": "002", "name": "Alicia Johnson", "email": "alicia@example.com"}
        )

        self.assertEqual(result.status, "false_positive")
        self.assertEqual(len(self.database.load_records()), 1)

    def test_rejects_invalid_record(self) -> None:
        result = self.system.validate_and_insert(
            {"id": "004", "name": "", "email": "missing-name@example.com"}
        )

        self.assertEqual(result.status, "invalid")
        self.assertEqual(len(self.database.load_records()), 0)


if __name__ == "__main__":
    unittest.main()

