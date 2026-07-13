from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any


Record = dict[str, Any]


@dataclass(frozen=True)
class ValidationResult:
    status: str
    message: str
    incoming: Record
    matched_record: Record | None = None
    similarity: float = 0.0
    timestamp: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )

    @property
    def accepted(self) -> bool:
        return self.status == "unique"

