from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class BoundaryViolation:
    reason_code: str
    message: str
    boundary: Any | None = None
    authority_holder: Any | None = None
    pretender: Any | None = None
    evidence: Any | None = None
    state: Any | None = None
    projection: Any | None = None
    next_action: Any | None = None


@dataclass(frozen=True)
class AuthorityDiagnostic:
    summary: str
    authority_ref: Any | None = None
    boundary: Any | None = None
    evidence: Any | None = None
    transition: Any | None = None
    reason_code: str | None = None


@dataclass(frozen=True)
class TransitionDiagnostic:
    summary: str
    transition: Any | None = None
    admitted: bool | None = None
    from_state: Any | None = None
    to_state: Any | None = None
    evidence: Any | None = None
    reason_code: str | None = None


@dataclass(frozen=True)
class ProjectionDiagnostic:
    summary: str
    projection: Any | None = None
    source_state: Any | None = None
    next_action: Any | None = None
    reason_code: str | None = None
    blockers: tuple[Any, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class FrontierTrace:
    """Read-only trace for the current minimal authority chain."""

    manager_name: str
    admissions: tuple[Any, ...] = field(default_factory=tuple)
    transitions: tuple[Any, ...] = field(default_factory=tuple)
    violations: tuple[BoundaryViolation, ...] = field(default_factory=tuple)
    current_state: Any | None = None
    projection: Any | None = None
    next_action: Any | None = None
    authority_ref: Any | None = None
    authority_diagnostic: AuthorityDiagnostic | None = None
    transition_diagnostics: tuple[TransitionDiagnostic, ...] = field(default_factory=tuple)
    projection_diagnostic: ProjectionDiagnostic | None = None

    def summary(self) -> str:
        return (
            f"{self.manager_name}: "
            f"{len(self.admissions)} admission(s), "
            f"{len(self.transitions)} transition(s)"
        )

    def timeline(self) -> tuple[Any, ...]:
        return self.admissions + self.transitions

    def boundary_violations(self) -> tuple[BoundaryViolation, ...]:
        return self.violations

    def next_action_reason(self) -> str:
        if self.next_action is None:
            return "NO_NEXT_ACTION_AVAILABLE"
        if getattr(self.next_action, "enabled", False):
            state_key = getattr(getattr(self.next_action, "source_state", None), "key", None)
            return (
                f"{self.next_action.key} is legal because it derives from "
                f"BoundaryState {state_key} and the current Projection."
            )
        reason_code = getattr(self.next_action, "reason_code", None) or "BLOCKED"
        return f"{self.next_action.key} is blocked by {reason_code}."

    def current_authority(self) -> Any | None:
        return self.authority_ref

    def authority_chain(self) -> tuple[Any, ...]:
        return self.transitions

    def authority_transfers(self) -> tuple[Any, ...]:
        if self.authority_ref is None:
            return ()
        return (self.authority_ref,)
