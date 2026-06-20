from frontier123 import (
    AdmissionResult,
    AuthorityRef,
    AuthorityStateManager,
    BoundaryState,
    BoundaryViolation,
    Evidence,
    Transition,
)


def test_evidence_is_human_readable_and_inspectable():
    evidence = Evidence(
        name="Artifact Produced",
        source="worker",
        payload={"artifact_id": "a1"},
        key="artifact_produced",
    )

    assert evidence.name == "Artifact Produced"
    assert evidence.source == "worker"
    assert evidence.payload["artifact_id"] == "a1"
    assert "Artifact Produced" in repr(evidence)


def test_admission_accepts_structurally_complete_evidence():
    manager = AuthorityStateManager(name="Artifact Boundary")
    evidence = Evidence(
        name="Artifact Produced",
        source="worker",
        payload={"artifact_id": "a1", "status": "complete"},
    )

    result = manager.admit(evidence)

    assert isinstance(result, AdmissionResult)
    assert result.admitted is True
    assert result.reason_code == "ADMITTED"
    assert result.message == "Evidence admitted."
    assert result.evidence is evidence
    assert result.boundary == "Artifact Boundary"


def test_admission_rejects_evidence_without_source():
    manager = AuthorityStateManager(name="Artifact Boundary")
    evidence = Evidence(
        name="Artifact Produced",
        source="",
        payload={"artifact_id": "a1"},
    )

    result = manager.admit(evidence)

    assert result.admitted is False
    assert result.reason_code == "EVIDENCE_SOURCE_REQUIRED"
    assert result.evidence is evidence
    assert result.boundary == "Artifact Boundary"
    assert isinstance(result.diagnostics[0], BoundaryViolation)
    assert result.diagnostics[0].reason_code == "EVIDENCE_SOURCE_REQUIRED"


def test_rejected_evidence_does_not_change_boundary_state():
    manager = AuthorityStateManager(name="Artifact Boundary")
    before = manager.state()
    evidence = Evidence(name="", source="worker", payload={"artifact_id": "a1"})

    result = manager.admit(evidence)

    assert result.admitted is False
    assert result.reason_code == "EVIDENCE_NAME_REQUIRED"
    assert manager.state() == before


def test_scheduler_done_observation_is_rejected_as_non_authority():
    manager = AuthorityStateManager(name="Artifact Boundary")
    before = manager.state()
    evidence = Evidence(
        name="Scheduler Marked Done",
        source="scheduler",
        payload={"status": "done"},
    )

    result = manager.admit(evidence)

    assert result.admitted is False
    assert result.reason_code == "SCHEDULER_INTENT_NOT_EXECUTION"
    assert result.message == "Scheduler state is not execution authority."
    assert result.diagnostics[0].pretender is evidence
    assert manager.state() == before


def test_job_completion_without_artifact_is_rejected():
    manager = AuthorityStateManager(name="Artifact Boundary")
    evidence = Evidence(
        name="Job Completed",
        source="job",
        payload={"status": "complete"},
    )

    result = manager.admit(evidence)

    assert result.admitted is False
    assert result.reason_code == "JOB_COMPLETION_REQUIRES_ARTIFACT"
    assert result.diagnostics[0].boundary == "Artifact Boundary"


def test_artifact_for_wrong_boundary_is_rejected():
    manager = AuthorityStateManager(name="Artifact Boundary")
    evidence = Evidence(
        name="Artifact Available",
        source="artifact",
        payload={"artifact_id": "a1", "boundary": "Other Boundary"},
    )

    result = manager.admit(evidence)

    assert result.admitted is False
    assert result.reason_code == "ARTIFACT_BOUNDARY_MISMATCH"


def test_ui_skip_attempt_is_rejected():
    manager = AuthorityStateManager(name="Artifact Boundary")
    evidence = Evidence(
        name="Skip Clicked",
        source="ui",
        payload={"action": "skip_state"},
    )

    result = manager.admit(evidence)

    assert result.admitted is False
    assert result.reason_code == "UI_CANNOT_SKIP_BOUNDARY_STATE"


def test_cache_observation_is_rejected_as_non_authority():
    manager = AuthorityStateManager(name="Artifact Boundary")
    evidence = Evidence(
        name="Cached Ready Status",
        source="cache",
        payload={"status": "ready"},
    )

    result = manager.admit(evidence)

    assert result.admitted is False
    assert result.reason_code == "CACHE_STATE_NOT_AUTHORITY"


def test_job_completion_with_artifact_transitions_boundary_state():
    manager = AuthorityStateManager(name="Artifact Boundary")
    before = manager.state()
    evidence = Evidence(
        name="Job Completed",
        source="job",
        payload={"status": "complete", "artifact_id": "a1"},
    )

    result = manager.admit(evidence)

    assert result.admitted is True
    assert result.reason_code == "ADMITTED"
    assert result.diagnostics == ()
    after = manager.state()
    assert isinstance(after, BoundaryState)
    assert after != before
    assert after.key == "job_completed"
    assert after.label == "Job Completed"
    assert after.attrs == {"status": "complete", "artifact_id": "a1"}


def test_accepted_evidence_records_authority_ref():
    manager = AuthorityStateManager(name="Artifact Boundary")
    evidence = Evidence(
        name="Artifact Produced",
        source="worker",
        payload={"artifact_id": "a1", "status": "complete"},
    )

    result = manager.admit(evidence)
    authority = manager.current_authority()

    assert result.admitted is True
    assert isinstance(authority, AuthorityRef)
    assert authority.kind == "boundary"
    assert authority.holder == "worker"
    assert authority.boundary == "Artifact Boundary"
    assert authority.acquired_by == "admitted_evidence"
    assert authority.evidence is evidence
    assert isinstance(authority.transition, Transition)
    assert authority.transition.evidence is evidence


def test_rejected_evidence_does_not_create_transition_or_authority_ref():
    manager = AuthorityStateManager(name="Artifact Boundary")
    before = manager.state()
    evidence = Evidence(
        name="Scheduler Marked Done",
        source="scheduler",
        payload={"status": "done"},
    )

    result = manager.admit(evidence)
    trace = manager.explain()

    assert result.admitted is False
    assert manager.state() == before
    assert manager.current_authority() is None
    assert trace.authority_chain() == ()
