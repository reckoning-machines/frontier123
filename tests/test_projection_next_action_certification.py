from examples.pm_day_example import build_pm_day_doctrine_demo
from frontier123 import AuthorityStateManager, Evidence, NextAction, Projection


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


def test_projection_derives_from_boundary_state_and_is_inspectable():
    manager = AuthorityStateManager(name="Artifact Boundary")
    manager.admit(accepted_evidence())
    state = manager.state()

    projection = manager.project()

    assert isinstance(projection, Projection)
    assert projection.key == state.key
    assert projection.label == state.label
    assert projection.fields["state_key"] == state.key
    assert projection.fields["state_label"] == state.label
    assert projection.fields["attrs"] == state.attrs
    assert projection.fields["authority_refs"] == tuple(state.authority_refs.keys())


def test_projection_is_read_only_and_creates_no_authority_or_transition():
    manager = AuthorityStateManager(name="Artifact Boundary")
    before_state = manager.state()
    before_authority = manager.current_authority()
    before_chain = manager.explain().authority_chain()

    first = manager.project()
    second = manager.project()

    assert isinstance(first, Projection)
    assert first == second
    assert manager.state() == before_state
    assert manager.current_authority() is before_authority
    assert manager.explain().authority_chain() == before_chain


def test_projection_remains_stable_until_boundary_state_changes():
    manager = AuthorityStateManager(name="Artifact Boundary")
    initial_projection = manager.project()

    rejected = manager.admit(rejected_evidence())
    after_rejection_projection = manager.project()
    accepted = manager.admit(accepted_evidence())
    after_acceptance_projection = manager.project()

    assert rejected.admitted is False
    assert after_rejection_projection == initial_projection
    assert accepted.admitted is True
    assert after_acceptance_projection != initial_projection
    assert after_acceptance_projection.reason_code is None


def test_next_action_is_single_governing_object_and_never_none():
    manager = AuthorityStateManager(name="Artifact Boundary")

    action = manager.next_action()

    assert isinstance(action, NextAction)
    assert action is not None
    assert not isinstance(action, (list, tuple, set))


def test_next_action_derives_from_boundary_state_and_projection():
    manager = AuthorityStateManager(name="Artifact Boundary")
    blocked_projection = manager.project()
    blocked_action = manager.next_action()

    assert blocked_projection.reason_code == "NO_ADMITTED_BOUNDARY_STATE"
    assert blocked_action.key == "blocked"
    assert blocked_action.reason_code == blocked_projection.reason_code
    assert blocked_action.source_state is manager.state()

    manager.admit(accepted_evidence())
    state = manager.state()
    projection = manager.project()
    action = manager.next_action()

    assert projection.reason_code is None
    assert action.key == f"acknowledge_{state.key}"
    assert action.label == f"Acknowledge {state.label}"
    assert action.source_state is state


def test_next_action_is_read_only():
    manager = AuthorityStateManager(name="Artifact Boundary")
    manager.admit(accepted_evidence())
    before_state = manager.state()
    before_authority = manager.current_authority()
    before_chain = manager.explain().authority_chain()

    first = manager.next_action()
    second = manager.next_action()

    assert first == second
    assert manager.state() == before_state
    assert manager.current_authority() is before_authority
    assert manager.explain().authority_chain() == before_chain


def test_rejected_evidence_does_not_change_projection_or_next_action():
    manager = AuthorityStateManager(name="Artifact Boundary")
    before_projection = manager.project()
    before_action = manager.next_action()

    result = manager.admit(rejected_evidence())

    assert result.admitted is False
    assert manager.project() == before_projection
    assert manager.next_action() == before_action


def test_accepted_evidence_may_change_next_action():
    manager = AuthorityStateManager(name="Artifact Boundary")
    before = manager.next_action()

    result = manager.admit(accepted_evidence())
    after = manager.next_action()

    assert result.admitted is True
    assert before.key == "blocked"
    assert before.enabled is False
    assert after.key == "acknowledge_artifact_produced"
    assert after.enabled is True
    assert after != before


def test_read_only_operations_do_not_mutate_boundary_state_or_authority_refs():
    manager = AuthorityStateManager(name="Artifact Boundary")
    manager.admit(accepted_evidence())
    before_state = manager.state()
    before_authority = manager.current_authority()
    before_chain = manager.explain().authority_chain()

    manager.current_authority()
    manager.explain()
    manager.project()
    manager.next_action()
    manager.current_authority(boundary="Artifact Boundary")
    manager.explain_authority()

    assert manager.state() == before_state
    assert manager.current_authority() is before_authority
    assert manager.explain().authority_chain() == before_chain


def test_smallest_useful_example_doctrine_is_certified():
    demo = build_pm_day_doctrine_demo()

    assert demo["rejected_result"].admitted is False
    assert demo["after_rejection_state"] == demo["initial_state"]
    assert demo["after_rejection_authority"] is None
    assert demo["after_rejection_projection"] == demo["initial_projection"]
    assert demo["after_rejection_action"] == demo["initial_action"]

    assert demo["accepted_result"].admitted is True
    assert demo["updated_state"] != demo["initial_state"]
    assert demo["current_authority"] is not None
    assert demo["current_authority"].evidence is demo["accepted_evidence"]
    assert demo["updated_projection"] != demo["initial_projection"]
    assert isinstance(demo["updated_action"], NextAction)
    assert demo["updated_action"].enabled is True
