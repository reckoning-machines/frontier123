from __future__ import annotations

from dataclasses import dataclass, field
from collections.abc import Mapping
from typing import Any

from .admission import AdmissionResult
from .diagnostics import (
    AuthorityDiagnostic,
    BoundaryViolation,
    FrontierTrace,
    ProjectionDiagnostic,
    TransitionDiagnostic,
)
from .evidence import Evidence
from .next_action import NextAction
from .projection import Projection
from .state import AuthorityRef, BoundaryState
from .transition import Transition


@dataclass
class AuthorityStateManager:
    """Minimal open-system authority manager for Evidence admission."""

    name: str
    _admissions: list[AdmissionResult] = field(default_factory=list, init=False)
    _transitions: list[Transition] = field(default_factory=list, init=False)
    _state: BoundaryState = field(init=False)

    def __post_init__(self) -> None:
        self._state = BoundaryState(
            key="not_initialized",
            label="Not initialized",
            active_boundary=self.name,
        )

    def admit(self, evidence: Evidence) -> AdmissionResult:
        if not isinstance(evidence, Evidence):
            raise TypeError("admit() requires an Evidence instance")

        result = self._evaluate_admission(evidence)
        self._admissions.append(result)
        if result.admitted:
            self._apply_admitted_evidence(evidence)
        return result

    def state(self) -> BoundaryState:
        return self._state

    def current_authority(self, boundary: str | None = None) -> AuthorityRef | None:
        if boundary is None:
            return next(iter(self._state.authority_refs.values()), None)
        return self._state.authority_refs.get(boundary)

    def explain_authority(self) -> FrontierTrace:
        return self.explain()

    def project(self) -> Projection:
        reason_code = "NO_ADMITTED_BOUNDARY_STATE" if self._state.key == "not_initialized" else None
        return Projection(
            key=self._state.key,
            label=self._state.label,
            fields={
                "manager": self.name,
                "boundary": self._state.active_boundary,
                "state_key": self._state.key,
                "state_label": self._state.label,
                "attrs": dict(self._state.attrs),
                "authority_refs": tuple(self._state.authority_refs.keys()),
            },
            blockers=self._state.blockers,
            reason_code=reason_code,
        )

    def next_action(self) -> NextAction:
        projection = self.project()
        if projection.reason_code is not None:
            return NextAction(
                key="blocked",
                label="Blocked",
                enabled=False,
                reason_code=projection.reason_code,
                blockers=projection.blockers,
                boundary=self.name,
                source_state=self._state,
            )
        return NextAction(
            key=f"acknowledge_{self._state.key}",
            label=f"Acknowledge {self._state.label}",
            enabled=True,
            reason_code=None,
            blockers=projection.blockers,
            boundary=self.name,
            source_state=self._state,
        )

    def explain(self) -> FrontierTrace:
        projection = self.project()
        next_action = self.next_action()
        authority_ref = self.current_authority()
        violations = tuple(
            diagnostic
            for admission in self._admissions
            for diagnostic in admission.diagnostics
            if isinstance(diagnostic, BoundaryViolation)
        )
        return FrontierTrace(
            manager_name=self.name,
            admissions=tuple(self._admissions),
            transitions=tuple(self._transitions),
            violations=violations,
            current_state=self._state,
            projection=projection,
            next_action=next_action,
            authority_ref=authority_ref,
            authority_diagnostic=self._authority_diagnostic(authority_ref),
            transition_diagnostics=tuple(
                self._transition_diagnostic(transition)
                for transition in self._transitions
            ),
            projection_diagnostic=self._projection_diagnostic(projection, next_action),
        )

    def _evaluate_admission(self, evidence: Evidence) -> AdmissionResult:
        if not evidence.name:
            return self._reject(
                evidence,
                "EVIDENCE_NAME_REQUIRED",
                "Evidence requires a human-readable name.",
            )
        if not evidence.source:
            return self._reject(
                evidence,
                "EVIDENCE_SOURCE_REQUIRED",
                "Evidence requires a source.",
            )
        if evidence.payload is None or not isinstance(evidence.payload, Mapping):
            return self._reject(
                evidence,
                "EVIDENCE_PAYLOAD_REQUIRED",
                "Evidence requires a mapping payload.",
            )

        payload = evidence.payload
        source = evidence.source.lower()

        if source == "scheduler":
            return self._reject(
                evidence,
                "SCHEDULER_INTENT_NOT_EXECUTION",
                "Scheduler state is not execution authority.",
            )

        if source == "job" and payload.get("status") == "complete" and not payload.get("artifact_id"):
            return self._reject(
                evidence,
                "JOB_COMPLETION_REQUIRES_ARTIFACT",
                "Job completion requires an artifact reference before admission.",
            )

        if source == "artifact" and payload.get("boundary") not in {None, self.name}:
            return self._reject(
                evidence,
                "ARTIFACT_BOUNDARY_MISMATCH",
                "Artifact observation does not match the active boundary.",
            )

        if source == "ui" and payload.get("action") == "skip_state":
            return self._reject(
                evidence,
                "UI_CANNOT_SKIP_BOUNDARY_STATE",
                "UI action cannot skip required BoundaryState.",
            )

        if source == "cache":
            return self._reject(
                evidence,
                "CACHE_STATE_NOT_AUTHORITY",
                "Cached state is not authority without admitted evidence.",
            )

        return AdmissionResult(
            admitted=True,
            reason_code="ADMITTED",
            message="Evidence admitted.",
            evidence=evidence,
            boundary=self.name,
        )

    def _apply_admitted_evidence(self, evidence: Evidence) -> None:
        from_state = self._state
        key = evidence.key or self._stable_key(evidence.name)
        to_state = BoundaryState(
            key=key,
            label=evidence.name,
            attrs=dict(evidence.payload),
            context=evidence.context,
            active_boundary=self.name,
            authority_refs={},
        )
        transition = Transition(
            from_state=from_state,
            to_state=to_state,
            reason_code="ADMITTED_EVIDENCE_TRANSITION",
            evidence=evidence,
            boundary=self.name,
        )
        authority_ref = AuthorityRef(
            kind="boundary",
            holder=evidence.source,
            boundary=self.name,
            acquired_by="admitted_evidence",
            evidence=evidence,
            transition=transition,
        )
        self._state = BoundaryState(
            key=to_state.key,
            label=to_state.label,
            attrs=to_state.attrs,
            context=to_state.context,
            active_boundary=to_state.active_boundary,
            authority_refs={self.name: authority_ref},
        )
        self._transitions.append(transition)

    def _stable_key(self, value: str) -> str:
        normalized = "".join(
            char.lower() if char.isalnum() else "_" for char in value.strip()
        )
        return "_".join(part for part in normalized.split("_") if part)

    def _reject(self, evidence: Evidence, reason_code: str, message: str) -> AdmissionResult:
        projection = self.project()
        next_action = self.next_action()
        violation = BoundaryViolation(
            reason_code=reason_code,
            message=message,
            boundary=self.name,
            authority_holder=self.current_authority(),
            pretender=evidence,
            evidence=evidence,
            state=self._state,
            projection=projection,
            next_action=next_action,
        )
        return AdmissionResult(
            admitted=False,
            reason_code=reason_code,
            message=message,
            evidence=evidence,
            boundary=self.name,
            diagnostics=(violation,),
        )

    def _authority_diagnostic(
        self, authority_ref: AuthorityRef | None
    ) -> AuthorityDiagnostic:
        if authority_ref is None:
            return AuthorityDiagnostic(
                summary=f"{self.name}: no admitted authority currently governs.",
                boundary=self.name,
                reason_code="NO_CURRENT_AUTHORITY",
            )
        return AuthorityDiagnostic(
            summary=(
                f"{authority_ref.holder} governs {authority_ref.boundary} "
                f"by {authority_ref.acquired_by}."
            ),
            authority_ref=authority_ref,
            boundary=authority_ref.boundary,
            evidence=authority_ref.evidence,
            transition=authority_ref.transition,
            reason_code="CURRENT_AUTHORITY",
        )

    def _transition_diagnostic(self, transition: Transition) -> TransitionDiagnostic:
        return TransitionDiagnostic(
            summary=(
                f"Transition {transition.reason_code} moved "
                f"{transition.from_state.key if transition.from_state else None} "
                f"to {transition.to_state.key if transition.to_state else None}."
            ),
            transition=transition,
            admitted=True,
            from_state=transition.from_state,
            to_state=transition.to_state,
            evidence=transition.evidence,
            reason_code=transition.reason_code,
        )

    def _projection_diagnostic(
        self, projection: Projection, next_action: NextAction
    ) -> ProjectionDiagnostic:
        if projection.reason_code is not None:
            summary = (
                f"Projection {projection.key} is blocked by "
                f"{projection.reason_code}."
            )
        else:
            summary = f"Projection {projection.key} derives from BoundaryState {self._state.key}."
        return ProjectionDiagnostic(
            summary=summary,
            projection=projection,
            source_state=self._state,
            next_action=next_action,
            reason_code=projection.reason_code,
            blockers=projection.blockers,
        )
