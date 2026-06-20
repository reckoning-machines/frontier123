from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping


@dataclass(frozen=True)
class Evidence:
    """A fact offered to the authority layer."""

    name: str
    source: str
    payload: Mapping[str, Any]
    key: str | None = None
    context: Mapping[str, Any] | None = None
    observed_at: Any | None = None

    def __repr__(self) -> str:
        key = f", key={self.key!r}" if self.key is not None else ""
        payload = dict(self.payload) if isinstance(self.payload, Mapping) else self.payload
        return (
            f"Evidence(name={self.name!r}, source={self.source!r}{key}, "
            f"payload={payload!r})"
        )
