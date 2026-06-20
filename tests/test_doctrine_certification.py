from frontier123 import (
    AdmissionResult,
    AuthorityStateManager,
    BoundaryState,
    BoundaryViolation,
    Evidence,
    Transition,
)


def accepted_evidence():
    return Evidence(
        name="Artifact Produced",
        source="worker",
        payload={"artifact_id": "a1", "status": "complete"},
    )


def rejected_scheduler_evidence():
    return Evidence(
        name="Scheduler Marked Done",
        source="scheduler",
        payload={"status": "done"},
    )


def test_evidence_alone_is_not_authority():
    manager = AuthorityStateManager(name="Artifact Boundary")
    before = manager.state()
    evidence = accepted_evidence()

    assert evidence.name == "Artifact Produced"
    assert manager.state() == before
    assert manager.current_authority() is None
    assert manager.explain().authority_chain() == ()


def test_admission_result_is_always_returned_and_inspectable():
    manager = AuthorityStateManager(name="Artifact Boundary")

    accepted = manager.admit(accepted_evidence())
    rejected = manager.admit(rejected_scheduler_evidence())

    assert isinstance(accepted, AdmissionResult)
    assert accepted.admitted is True
    assert accepted.reason_code == "ADMITTED"
    assert accepted.message == "Evidence admitted."
    assert accepted.evidence.name == "Artifact Produced"
    assert accepted.boundary == "Artifact Boundary"

    assert isinstance(rejected, AdmissionResult)
    assert rejected.admitted is False
    assert rejected.reason_code == "SCHEDULER_INTENT_NOT_EXECUTION"
    assert rejected.evidence.source == "scheduler"
    assert rejected.boundary == "Artifact Boundary"


def test_rejected_evidence_has_stable_reason_code_and_diagnostics():
    manager = AuthorityStateManager(name="Artifact Boundary")
    evidence = rejected_scheduler_evidence()

    result = manager.admit(evidence)

    assert result.admitted is False
    assert result.reason_code == "SCHEDULER_INTENT_NOT_EXECUTION"
    assert result.diagnostics
    assert isinstance(result.diagnostics[0], BoundaryViolation)
    assert result.diagnostics[0].reason_code == "SCHEDULER_INTENT_NOT_EXECUTION"
    assert result.diagnostics[0].pretender is evidence


def test_boundary_state_changes_only_through_accepted_crossing():
    manager = AuthorityStateManager(name="Artifact Boundary")
    initial = manager.state()

    rejected = manager.admit(rejected_scheduler_evidence())
    after_rejection = manager.state()
    accepted = manager.admit(accepted_evidence())
    after_acceptance = manager.state()

    assert rejected.admitted is False
    assert after_rejection == initial
    assert accepted.admitted is True
    assert after_acceptance != initial
    assert isinstance(after_acceptance, BoundaryState)
    assert after_acceptance.key == "artifact_produced"


def test_rejected_evidence_cannot_create_transition():
    manager = AuthorityStateManager(name="Artifact Boundary")

    result = manager.admit(rejected_scheduler_evidence())
    trace = manager.explain()

    assert result.admitted is False
    assert trace.authority_chain() == ()
    assert trace.timeline() == (result,)


def test_accepted_evidence_creates_inspectable_transition():
    manager = AuthorityStateManager(name="Artifact Boundary")
    evidence = accepted_evidence()
    before = manager.state()

    result = manager.admit(evidence)
    transition = manager.explain().authority_chain()[0]

    assert result.admitted is True
    assert isinstance(transition, Transition)
    assert transition.from_state is before
    assert transition.to_state.key == "artifact_produced"
    assert transition.reason_code == "ADMITTED_EVIDENCE_TRANSITION"
    assert transition.evidence is evidence
    assert transition.boundary == "Artifact Boundary"


def test_raw_external_state_surfaces_cannot_govern_without_admission():
    manager = AuthorityStateManager(name="Artifact Boundary")
    before = manager.state()
    observations = [
        Evidence("Scheduler Done", "scheduler", {"status": "done"}),
        Evidence("Cached Ready", "cache", {"status": "ready"}),
        Evidence("Skip Clicked", "ui", {"action": "skip_state"}),
        Evidence("Wrong Artifact", "artifact", {"artifact_id": "a1", "boundary": "Other Boundary"}),
    ]

    results = [manager.admit(observation) for observation in observations]

    assert [result.admitted for result in results] == [False, False, False, False]
    assert manager.state() == before
    assert manager.current_authority() is None
    assert manager.explain().authority_chain() == ()
