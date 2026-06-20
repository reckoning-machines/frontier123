from examples.pm_day_example import build_pm_day_doctrine_demo
from frontier123 import AuthorityRef, BoundaryState, NextAction, Projection, Transition


def test_rejected_observation_does_not_change_boundary_state():
    demo = build_pm_day_doctrine_demo()

    assert demo["rejected_result"].admitted is False
    assert demo["rejected_result"].reason_code == "SCHEDULER_INTENT_NOT_EXECUTION"
    assert demo["after_rejection_state"] == demo["initial_state"]


def test_rejected_observation_does_not_change_authority_ref():
    demo = build_pm_day_doctrine_demo()

    assert demo["initial_authority"] is None
    assert demo["after_rejection_authority"] is None


def test_accepted_observation_creates_transition():
    demo = build_pm_day_doctrine_demo()
    transitions = demo["trace"].authority_chain()

    assert demo["accepted_result"].admitted is True
    assert len(transitions) == 1
    assert isinstance(transitions[0], Transition)
    assert transitions[0].evidence is demo["accepted_evidence"]


def test_accepted_observation_updates_boundary_state():
    demo = build_pm_day_doctrine_demo()
    state = demo["updated_state"]

    assert isinstance(state, BoundaryState)
    assert state.key == "evidence_admitted"
    assert state.label == "Position Snapshot Uploaded"
    assert state.attrs == {"snapshot_id": "snap-001"}


def test_accepted_observation_creates_authority_ref():
    demo = build_pm_day_doctrine_demo()
    authority = demo["current_authority"]

    assert isinstance(authority, AuthorityRef)
    assert authority.kind == "boundary"
    assert authority.holder == "operator"
    assert authority.boundary == "Position Snapshot Authority"
    assert authority.evidence is demo["accepted_evidence"]


def test_projection_updates_after_accepted_observation():
    demo = build_pm_day_doctrine_demo()
    projection = demo["updated_projection"]

    assert isinstance(projection, Projection)
    assert projection.key == "evidence_admitted"
    assert projection.reason_code is None
    assert projection.fields["attrs"] == {"snapshot_id": "snap-001"}
    assert demo["after_rejection_projection"] == demo["initial_projection"]


def test_next_action_updates_after_accepted_observation():
    demo = build_pm_day_doctrine_demo()
    action = demo["updated_action"]

    assert isinstance(action, NextAction)
    assert action.key == "acknowledge_evidence_admitted"
    assert action.enabled is True
    assert action.reason_code is None
    assert demo["after_rejection_action"] == demo["initial_action"]


def test_exactly_one_next_action_exists():
    demo = build_pm_day_doctrine_demo()

    assert isinstance(demo["initial_action"], NextAction)
    assert isinstance(demo["after_rejection_action"], NextAction)
    assert isinstance(demo["updated_action"], NextAction)
