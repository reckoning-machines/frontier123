from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Transition:
    """An accepted authority crossing into BoundaryState."""

    from_state: Any | None = None
    to_state: Any | None = None
    reason_code: str = "ADMITTED_EVIDENCE_TRANSITION"
    evidence: Any | None = None
    boundary: str | None = None
    internal_rule: str | None = None
