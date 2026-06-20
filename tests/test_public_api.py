from frontier123 import (
    AdmissionResult,
    AuthorityStateManager,
    BoundaryState,
    BoundaryViolation,
    Evidence,
    NextAction,
    Projection,
    Transition,
)


def test_public_api_exports_doctrine_objects():
    manager = AuthorityStateManager(name="Artifact Boundary")
    evidence = Evidence(
        name="Artifact Produced",
        source="worker",
        payload={"artifact_id": "a1", "status": "complete"},
    )

    result = manager.admit(evidence)
    state = manager.state()
    authority = manager.current_authority()
    projection = manager.project()
    action = manager.next_action()
    trace = manager.explain()

    assert isinstance(result, AdmissionResult)
    assert isinstance(state, BoundaryState)
    assert authority is not None
    assert isinstance(projection, Projection)
    assert projection.key == state.key
    assert projection.fields["state_key"] == state.key
    assert projection.fields["attrs"] == state.attrs
    assert isinstance(action, NextAction)
    assert action.key == "acknowledge_artifact_produced"
    assert action.enabled is True
    assert action.reason_code is None
    assert action.source_state is state
    assert trace.summary() == "Artifact Boundary: 1 admission(s), 1 transition(s)"
    assert isinstance(trace.authority_chain()[0], Transition)


def test_rejected_admission_is_visible_in_trace():
    manager = AuthorityStateManager(name="Artifact Boundary")
    evidence = Evidence(
        name="Scheduler Marked Done",
        source="scheduler",
        payload={"status": "done"},
    )

    result = manager.admit(evidence)
    trace = manager.explain()

    assert result.admitted is False
    assert trace.timeline() == (result,)
    assert isinstance(result.diagnostics[0], BoundaryViolation)


def test_current_authority_and_explain_authority_are_read_only():
    manager = AuthorityStateManager(name="Artifact Boundary")
    before = manager.state()

    assert manager.current_authority() is None
    trace = manager.explain_authority()

    assert manager.state() == before
    assert trace.summary() == "Artifact Boundary: 0 admission(s), 0 transition(s)"


def test_projection_and_next_action_before_admission_are_blocked():
    manager = AuthorityStateManager(name="Artifact Boundary")
    state = manager.state()
    projection = manager.project()
    action = manager.next_action()

    assert projection.key == state.key
    assert projection.reason_code == "NO_ADMITTED_BOUNDARY_STATE"
    assert action.key == "blocked"
    assert action.enabled is False
    assert action.reason_code == "NO_ADMITTED_BOUNDARY_STATE"
    assert action.source_state is state


def test_projection_and_next_action_are_read_only():
    manager = AuthorityStateManager(name="Artifact Boundary")
    manager.admit(
        Evidence(
            name="Artifact Produced",
            source="worker",
            payload={"artifact_id": "a1", "status": "complete"},
        )
    )
    before = manager.state()

    projection = manager.project()
    action = manager.next_action()

    assert manager.state() == before
    assert projection.fields["attrs"] == {"artifact_id": "a1", "status": "complete"}
    assert action.enabled is True


def test_rejected_external_state_cannot_create_projection_or_next_action():
    manager = AuthorityStateManager(name="Artifact Boundary")
    before = manager.state()

    result = manager.admit(
        Evidence(
            name="Cached Ready Status",
            source="cache",
            payload={"status": "ready"},
        )
    )
    projection = manager.project()
    action = manager.next_action()

    assert result.admitted is False
    assert manager.state() == before
    assert projection.key == "not_initialized"
    assert projection.reason_code == "NO_ADMITTED_BOUNDARY_STATE"
    assert action.key == "blocked"
    assert action.enabled is False


def test_next_action_is_single_governing_object():
    manager = AuthorityStateManager(name="Artifact Boundary")
    manager.admit(
        Evidence(
            name="Artifact Produced",
            source="worker",
            payload={"artifact_id": "a1", "status": "complete"},
        )
    )

    action = manager.next_action()

    assert isinstance(action, NextAction)
    assert not isinstance(action, (list, tuple, set))
