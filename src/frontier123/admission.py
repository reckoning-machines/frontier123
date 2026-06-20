from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .evidence import Evidence


@dataclass(frozen=True)
class AdmissionResult:
    """Inspectable result of deciding whether Evidence enters authority."""

    admitted: bool
    reason_code: str
    message: str
    evidence: Evidence
    boundary: Any | None = None
    diagnostics: tuple[Any, ...] = field(default_factory=tuple)

    def __repr__(self) -> str:
        return (
            "AdmissionResult("
            f"admitted={self.admitted!r}, "
            f"reason_code={self.reason_code!r}, "
            f"message={self.message!r}, "
            f"evidence={self.evidence!r})"
        )
