from __future__ import annotations

from data_redundancy.classifier import RedundancyRemovalSystem
from data_redundancy.database import JsonCloudDatabase


def main() -> None:
    database = JsonCloudDatabase("cloud_database.json")
    system = RedundancyRemovalSystem(
        database=database,
        required_fields=("id", "name", "email"),
    )

    sample_records = [
        {"id": "001", "name": "Alice Johnson", "email": "alice@example.com"},
        {"id": "001", "name": " Alice   Johnson ", "email": "ALICE@example.com"},
        {"id": "002", "name": "Alicia Johnson", "email": "alicia@example.com"},
        {"id": "003", "name": "Brian Carter", "email": "brian@example.com"},
    ]

    for record in sample_records:
        result = system.validate_and_insert(record)
        print(f"{result.status.upper()}: {result.message}")
        if result.matched_record:
            print(f"  similarity={result.similarity:.2f}")


if __name__ == "__main__":
    main()

