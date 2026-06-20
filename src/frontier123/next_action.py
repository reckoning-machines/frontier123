from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class NextAction:
    """The single derived action at a boundary."""

    key: str
    label: str
    enabled: bool
    reason_code: str | None = None
    blockers: tuple[Any, ...] = field(default_factory=tuple)
    boundary: str | None = None
    source_state: Any | None = None
