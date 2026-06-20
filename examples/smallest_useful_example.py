from frontier123 import AuthorityStateManager, Evidence


manager = AuthorityStateManager(name="Artifact Boundary")

result = manager.admit(
    Evidence(
        name="Artifact Produced",
        source="worker",
        payload={"artifact_id": "a1", "status": "complete"},
    )
)

if not result.admitted:
    print(result.reason_code)

state = manager.state()
authority = manager.current_authority()
projection = manager.project()
action = manager.next_action()
trace = manager.explain()

print(result)
print(state)
print(authority)
print(projection)
print(action)
print(trace.summary())
