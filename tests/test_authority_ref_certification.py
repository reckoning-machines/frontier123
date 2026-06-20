from frontier123 import AuthorityRef, AuthorityStateManager, Evidence


def accepted_evidence():
    return Evidence(
        name="Artifact Produced",
        source="worker",
        payload={"artifact_id": "a1", "status": "complete"},
    )


def rejected_evidence():
    return Evidence(
        name="Cached Ready Status",
        source="cache",
        payload={"status": "ready"},
    )


def test_authority_ref_absent_before_admission_and_after_rejection():
    manager = AuthorityStateManager(name="Artifact Boundary")
    before = manager.state()

    result = manager.admit(rejected_evidence())

    assert result.admitted is False
    assert manager.state() == before
    assert manager.current_authority() is None
    assert manager.state().authority_refs == {}


def test_authority_ref_appears_only_after_accepted_crossing():
    manager = AuthorityStateManager(name="Artifact Boundary")
    evidence = accepted_evidence()

    result = manager.admit(evidence)
    authority = manager.current_authority()

    assert result.admitted is True
    assert isinstance(authority, AuthorityRef)
    assert authority.kind == "boundary"
    assert authority.holder == "worker"
    assert authority.boundary == "Artifact Boundary"
    assert authority.acquired_by == "admitted_evidence"
    assert authority.evidence is evidence
    assert authority.transition is not None
    assert authority.transition.evidence is evidence


def test_boundary_state_exposes_authority_metadata_as_authority_refs():
    manager = AuthorityStateManager(name="Artifact Boundary")

    manager.admit(accepted_evidence())
    state = manager.state()

    assert tuple(state.authority_refs) == ("Artifact Boundary",)
    assert all(isinstance(value, AuthorityRef) for value in state.authority_refs.values())
    assert state.authority_refs["Artifact Boundary"] is manager.current_authority()


def test_current_authority_by_boundary_is_explicit():
    manager = AuthorityStateManager(name="Artifact Boundary")

    manager.admit(accepted_evidence())

    assert manager.current_authority(boundary="Artifact Boundary") is manager.current_authority()
    assert manager.current_authority(boundary="Other Boundary") is None


def test_current_authority_is_read_only_repeatable_and_stable():
    manager = AuthorityStateManager(name="Artifact Boundary")
    manager.admit(accepted_evidence())
    before_state = manager.state()
    before_trace = manager.explain()

    first = manager.current_authority()
    second = manager.current_authority()
    third = manager.current_authority(boundary="Artifact Boundary")

    assert first is second
    assert second is third
    assert manager.state() == before_state
    assert manager.explain().authority_chain() == before_trace.authority_chain()


def test_raw_external_state_does_not_create_manager_authority_ref():
    manager = AuthorityStateManager(name="Artifact Boundary")
    raw_external_state = {"status": "ready", "artifact_id": "a1"}
    evidence_not_admitted = Evidence(
        name="Artifact Produced",
        source="worker",
        payload=raw_external_state,
    )

    assert evidence_not_admitted.payload is raw_external_state
    assert manager.current_authority() is None
    assert manager.state().authority_refs == {}

    result = manager.admit(rejected_evidence())

    assert result.admitted is False
    assert manager.current_authority() is None
    assert manager.state().authority_refs == {}
