from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping


@dataclass(frozen=True)
class Projection:
    """Read-only derived output for display or API consumption."""

    key: str
    label: str
    fields: Mapping[str, Any] = field(default_factory=dict)
    blockers: tuple[Any, ...] = field(default_factory=tuple)
    reason_code: str | None = None
