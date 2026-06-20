from frontier123 import (
    AuthorityDiagnostic,
    AuthorityRef,
    AuthorityStateManager,
    BoundaryViolation,
    Evidence,
    NextAction,
    ProjectionDiagnostic,
    TransitionDiagnostic,
)


def accepted_evidence():
    return Evidence(
        name="Artifact Produced",
        source="worker",
        payload={"artifact_id": "a1", "status": "complete"},
    )


def rejected_evidence():
    return Evidence(
        name="Scheduler Marked Done",
        source="scheduler",
        payload={"status": "done"},
    )


def test_trace_explains_rejected_observation_without_state_change():
    manager = AuthorityStateManager(name="Artifact Boundary")
    before = manager.state()
    evidence = rejected_evidence()

    result = manager.admit(evidence)
    trace = manager.explain()
    violations = trace.boundary_violations()

    assert result.admitted is False
    assert trace.current_state == before
    assert trace.projection.key == "not_initialized"
    assert isinstance(trace.next_action, NextAction)
    assert trace.next_action.key == "blocked"
    assert trace.current_authority() is None
    assert trace.authority_transfers() == ()
    assert len(violations) == 1
    assert isinstance(violations[0], BoundaryViolation)
    assert violations[0].reason_code == "SCHEDULER_INTENT_NOT_EXECUTION"
    assert violations[0].pretender is evidence
    assert violations[0].evidence is evidence
    assert violations[0].state == before
    assert violations[0].projection.key == "not_initialized"
    assert violations[0].next_action.key == "blocked"


def test_trace_explains_current_authority_after_accepted_crossing():
    manager = AuthorityStateManager(name="Artifact Boundary")
    evidence = accepted_evidence()

    manager.admit(evidence)
    trace = manager.explain()
    authority = trace.current_authority()

    assert isinstance(authority, AuthorityRef)
    assert authority.holder == "worker"
    assert authority.evidence is evidence
    assert authority.transition in trace.authority_chain()
    assert trace.authority_transfers() == (authority,)
    assert isinstance(trace.authority_diagnostic, AuthorityDiagnostic)
    assert trace.authority_diagnostic.authority_ref is authority
    assert trace.authority_diagnostic.evidence is evidence
    assert trace.authority_diagnostic.transition is authority.transition
    assert trace.authority_diagnostic.reason_code == "CURRENT_AUTHORITY"


def test_trace_explains_transition_projection_and_next_action():
    manager = AuthorityStateManager(name="Artifact Boundary")

    manager.admit(accepted_evidence())
    trace = manager.explain()

    assert len(trace.transition_diagnostics) == 1
    transition_diagnostic = trace.transition_diagnostics[0]
    assert isinstance(transition_diagnostic, TransitionDiagnostic)
    assert transition_diagnostic.admitted is True
    assert transition_diagnostic.transition is trace.authority_chain()[0]
    assert transition_diagnostic.from_state.key == "not_initialized"
    assert transition_diagnostic.to_state.key == "artifact_produced"
    assert transition_diagnostic.reason_code == "ADMITTED_EVIDENCE_TRANSITION"

    assert isinstance(trace.projection_diagnostic, ProjectionDiagnostic)
    assert trace.projection_diagnostic.projection is trace.projection
    assert trace.projection_diagnostic.source_state is trace.current_state
    assert trace.projection_diagnostic.next_action is trace.next_action
    assert trace.projection_diagnostic.reason_code is None
    assert trace.next_action_reason() == (
        "acknowledge_artifact_produced is legal because it derives from "
        "BoundaryState artifact_produced and the current Projection."
    )


def test_trace_explains_blocked_next_action_before_admission():
    manager = AuthorityStateManager(name="Artifact Boundary")

    trace = manager.explain()

    assert trace.summary() == "Artifact Boundary: 0 admission(s), 0 transition(s)"
    assert trace.next_action.key == "blocked"
    assert trace.next_action_reason() == "blocked is blocked by NO_ADMITTED_BOUNDARY_STATE."
    assert trace.projection_diagnostic.reason_code == "NO_ADMITTED_BOUNDARY_STATE"
    assert trace.authority_diagnostic.reason_code == "NO_CURRENT_AUTHORITY"
    assert trace.current_authority() is None


def test_explain_is_read_only():
    manager = AuthorityStateManager(name="Artifact Boundary")
    manager.admit(accepted_evidence())
    before_state = manager.state()
    before_authority = manager.current_authority()
    before_chain = manager.explain().authority_chain()

    first = manager.explain()
    second = manager.explain()

    assert first.current_state == before_state
    assert second.current_state == before_state
    assert manager.state() == before_state
    assert manager.current_authority() is before_authority
    assert manager.explain().authority_chain() == before_chain
