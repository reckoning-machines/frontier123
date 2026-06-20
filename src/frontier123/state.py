from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping


@dataclass(frozen=True)
class AuthorityRef:
    """Authority metadata answering who governs a boundary."""

    kind: str
    holder: str
    boundary: str | None = None
    acquired_by: str | None = None
    evidence: Any | None = None
    transition: Any | None = None


@dataclass(frozen=True)
class BoundaryState:
    """Canonical operational truth at a declared boundary."""

    key: str
    label: str
    attrs: Mapping[str, Any] = field(default_factory=dict)
    context: Mapping[str, Any] | None = None
    blockers: tuple[Any, ...] = field(default_factory=tuple)
    active_boundary: str | None = None
    authority_refs: Mapping[str, AuthorityRef] = field(default_factory=dict)
