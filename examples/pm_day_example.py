from frontier123 import AuthorityStateManager, Evidence


def describe(label, value):
    print(label)
    print(value)
    print()


def build_pm_day_doctrine_demo():
    manager = AuthorityStateManager(name="Position Snapshot Authority")

    initial_state = manager.state()
    initial_projection = manager.project()
    initial_action = manager.next_action()
    initial_authority = manager.current_authority()

    rejected_evidence = Evidence(
        name="Scheduler Complete",
        source="scheduler",
        payload={},
    )
    rejected_result = manager.admit(rejected_evidence)

    after_rejection_state = manager.state()
    after_rejection_projection = manager.project()
    after_rejection_action = manager.next_action()
    after_rejection_authority = manager.current_authority()

    accepted_evidence = Evidence(
        name="Position Snapshot Uploaded",
        key="evidence_admitted",
        source="operator",
        payload={"snapshot_id": "snap-001"},
    )
    accepted_result = manager.admit(accepted_evidence)

    updated_state = manager.state()
    current_authority = manager.current_authority()
    updated_projection = manager.project()
    updated_action = manager.next_action()
    trace = manager.explain()

    return {
        "manager": manager,
        "initial_state": initial_state,
        "initial_projection": initial_projection,
        "initial_action": initial_action,
        "initial_authority": initial_authority,
        "rejected_evidence": rejected_evidence,
        "rejected_result": rejected_result,
        "after_rejection_state": after_rejection_state,
        "after_rejection_projection": after_rejection_projection,
        "after_rejection_action": after_rejection_action,
        "after_rejection_authority": after_rejection_authority,
        "accepted_evidence": accepted_evidence,
        "accepted_result": accepted_result,
        "updated_state": updated_state,
        "current_authority": current_authority,
        "updated_projection": updated_projection,
        "updated_action": updated_action,
        "trace": trace,
    }


def main():
    demo = build_pm_day_doctrine_demo()

    print("SECTION 1")
    describe("Current State", demo["initial_state"])

    print("SECTION 2")
    describe("Current Projection", demo["initial_projection"])

    print("SECTION 3")
    describe("Current Next Action", demo["initial_action"])

    print("SECTION 4")
    describe("Rejected Observation", demo["rejected_evidence"])
    describe("AdmissionResult", demo["rejected_result"])
    describe("Diagnostics", demo["rejected_result"].diagnostics)
    describe("BoundaryState unchanged", demo["after_rejection_state"])
    describe("Authority unchanged", demo["after_rejection_authority"])

    print("SECTION 5")
    describe("Accepted Observation", demo["accepted_evidence"])
    describe("AdmissionResult", demo["accepted_result"])
    describe("Transition", demo["trace"].authority_chain()[-1])

    print("SECTION 6")
    describe("Updated BoundaryState", demo["updated_state"])

    print("SECTION 7")
    describe("Current Authority", demo["current_authority"])

    print("SECTION 8")
    describe("Updated Projection", demo["updated_projection"])

    print("SECTION 9")
    describe("Updated Next Action", demo["updated_action"])


if __name__ == "__main__":
    main()
