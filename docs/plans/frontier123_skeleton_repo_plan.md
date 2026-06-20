# frontier123 Skeleton Repo Plan

Package name: `frontier123`

Alternative name to preserve in docs: `boundary123`

Primary public object: `AuthorityStateManager`

## Objective

Start a doctrine-first Reckoning Machines Python package for Operational Authority State Management.

`frontier123` is an open-system authority management framework built around admission of external observations.

`frontier123` is a framework for managing authority crossings in open systems.

`frontier123` manages authority crossings across real-world time, state, and workflow boundaries.

`frontier123` is designed for open systems. The first implementation must prove that external observations enter as Evidence, not trusted Events.

This pass creates documentation only. No package implementation, no `src` package, no tests, and no `pyproject.toml` are created yet.

The contracts must prevent implementation drift into a generic state machine, generic workflow engine, event sourcing framework, or React-like state manager.

The contracts must also prevent implementation drift into a state-machine-first design. State transition is one consequence of authority crossing; authority management is the primary concern.

The first implementation must be easy to understand in 5 minutes and useful in 15 minutes.

## Documentation-First Sequence

The repo starts in this order:

1. Contracts.
2. Plans.
3. Minimal package skeleton.
4. Evidence and Admission.
5. BoundaryState, AuthorityRef, and Transition.
6. Projection, NextAction, and current-authority reads.
7. PM-day-style example.
8. Tests.
9. Debug boundary diagnostics.
10. Integration examples.

Implementation starts only after the contracts are accepted.

## Current Deliverables

This documentation pass creates:

```text
docs/contracts/frontier123_core_contract.md
docs/contracts/authority_state_manager_contract.md
docs/contracts/evidence_admission_transition_contract.md
docs/contracts/state_projection_next_action_contract.md
docs/contracts/authority_boundary_contract.md
docs/contracts/debug_boundary_diagnostics_contract.md
docs/plans/frontier123_skeleton_repo_plan.md
README.md
```

## Future Target Repo Shape

This is the future target shape. Do not create it during the docs-only pass.

```text
frontier123/
  pyproject.toml
  README.md
  docs/
    contracts/
    plans/
  src/frontier123/
    __init__.py
    evidence.py
    admission.py
    transition.py
    state.py
    projection.py
    next_action.py
    boundary.py
    diagnostics.py
    authority_state_manager.py
  examples/
    pm_day_example.py
    runtime_authority_example.py
  tests/
    test_authority_doctrine.py
    test_boundary_diagnostics.py
    test_pm_day_example.py
```

## Anti-Overbuild Constraints

Do not add:

- workflow engine
- scheduler
- database
- ORM
- React integration
- async runtime
- plugin framework
- service container
- global registry
- decorators
- forced inheritance hierarchy
- hidden magic
- persistence ownership
- event bus

Use plain Python objects first.

Use dataclasses and pytest when implementation begins.

## First Public API Direction

The future API should preserve this object-first shape:

```python
from frontier123 import AuthorityStateManager, Evidence

pm_day = AuthorityStateManager(
    name="PM Day",
    initial_state="Waiting for Position Snapshot",
)

result = pm_day.admit(
    Evidence(
        name="Position Snapshot Uploaded",
        payload={"upload_id": "abc123"},
        source="portfolio_server",
    )
)

projection = pm_day.project()
next_action = pm_day.next_action()
trace = pm_day.explain()
```

The API must be human-readable without sacrificing stable machine semantics.

## Smallest Useful Example Requirement

The first implementation must preserve this smallest useful path:

```python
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
```

A new engineer must be able to see:

1. What problem this solves.
2. What object to instantiate.
3. What Evidence is.
4. How Admission works.
5. How to inspect rejection.
6. How to get BoundaryState.
7. How to get Projection.
8. How to get NextAction.
9. How to ask "who is in charge?"
10. How to debug "why am I blocked?"

## Future Core Objects

The first implementation should define:

- AuthorityStateManager
- Evidence
- Admission
- AdmissionResult
- AuthorityRef
- Transition
- BoundaryState
- Projection
- NextAction
- Boundary
- Blocker
- FrontierTrace
- BoundaryViolation
- AuthorityDiagnostic
- TransitionDiagnostic
- ProjectionDiagnostic

## Minimal Integration Path

Step 1: Wrap existing events, rows, objects, API responses, artifacts, jobs, uploads, or scheduler records as Evidence.

Step 2: Define simple Admission rules.

Step 3: Define legal Transitions.

Step 4: Expose BoundaryState.

Step 5: Return Projection and NextAction to UI or API.

Step 6: Use explain/debug to find boundary confusion.

No migration is required at first.

## Target Integration Examples

PMDayState can map uploads, events, and artifacts into Evidence.

Execution workflows can map scheduler intent, worker execution, handoffs, approvals, and completion into Evidence.

Artifact pipelines can map artifact production and artifact availability into Evidence.

fin123 repository registry can map repository identity and context into BoundaryState attrs.

runtime state authority can expose namespace and runtime truth through AuthorityStateManager.

ETL pipelines can map extract, transform, load, validation, and replay observations into Evidence.

Operational dashboards consume Projection and NextAction only.

Human approval workflows can map approval and rejection observations into Evidence.

UI consumes Projection and NextAction only.

Debug tools expose boundary violations without requiring existing tables to be replaced first.

These integrations work because they all involve authority crossings across time, state, and workflow boundaries.

## Authority Transfer

Many accepted boundary crossings result in authority transfer.

Authority transfer occurs when responsibility for governing operational reality moves from one admitted authority holder to another.

Examples:

- scheduler intent -> worker execution
- worker execution -> artifact availability
- artifact availability -> operator download
- operator upload -> current book authority
- repository identity -> runtime namespace authority
- replay observation -> historical authority
- live observation -> current authority

Authority transfer must be explicit.

Authority transfer must be based on admitted Evidence or an explicitly declared internal rule.

Authority transfer must be recorded by Transition or resulting BoundaryState `authority_refs`.

Raw external state cannot transfer authority by itself.

A rejected observation cannot transfer authority.

Authority transfer may update AuthorityRef.

Authority transfer may be blocked by time, state, or workflow boundary violations.

Authority transfer must be explainable by debug traces.

State transition is one consequence of accepted authority crossing.

Authority transfer is often the operational meaning of that crossing.

Do not let implementation reduce transfers to generic state changes.

## Future PM-Day-Like Example

The first implementation example should be PM-day-like but generic.

Example future states:

- `not_initialized`
- `waiting_for_position_snapshot`
- `waiting_for_preopen_fills`
- `ready_to_generate`
- `ready_to_download`
- `ready_to_upload_fills`
- `complete`
- `blocked`

Example future evidence:

- `initialize_day`
- `position_snapshot_uploaded`
- `preopen_fills_uploaded`
- `artifact_available`
- `download_completed`
- `fills_uploaded`

Example future next actions:

- `initialize_day`
- `upload_position_snapshot`
- `upload_fills`
- `generate_artifact`
- `download_artifact`
- `complete`
- `blocked`

## Implementation Phases

Phase 1: Minimal package skeleton.

Create `pyproject.toml`, `src/frontier123/__init__.py`, and empty module files only after contracts are accepted.

Phase 2: Evidence, Admission, AdmissionResult.

Implement Evidence and Admission before generic transition or state machinery.

Reason: `frontier123` is for open systems where events are observations seeking admission.

The package must first model how partially trusted observations become eligible to influence operational reality.

This phase must include:

- Evidence object shape
- Admission object or result shape
- inspectable AdmissionResult
- AdmissionResult fields: admitted, `reason_code`, label or message, Evidence reference, optional Boundary reference, optional diagnostics
- accepted Evidence path
- rejected Evidence path
- stable `reason_code` for rejection
- human-readable rejection label or message
- diagnostics for rejected Evidence
- proof that rejected Evidence cannot affect BoundaryState

### Admission First Principle

`frontier123` does not begin with state.

`frontier123` begins with observations seeking admission.

The first executable proof of the package should demonstrate:

1. Observation arrives.
2. Observation becomes Evidence.
3. Admission evaluates Evidence.
4. Evidence is accepted or rejected.
5. Only accepted Evidence can participate in Transition.

This proof is more important than the first BoundaryState implementation.

If this principle is missed, the package will collapse into Yet Another State Machine Library with prettier names.

Phase 3: BoundaryState, AuthorityRef, and Transition.

Implement BoundaryState, AuthorityRef, and legal Transition only after Evidence, Admission, and AdmissionResult exist.

Transition must consume admitted Evidence or an explicitly declared internal transition rule.

AuthorityRef must not be created from raw external state without Admission and Transition.

Authority transfer must be recorded by Transition or resulting BoundaryState `authority_refs`.

Phase 4: Projection, NextAction, and current-authority reads.

Implement read-only Projection, exactly one governing NextAction, and read-only current-authority inspection.

Future API sketch:

```python
manager.current_authority()
manager.current_authority(boundary="position_authority")
manager.explain_authority()
```

Current-authority reads must not mutate BoundaryState.

Phase 5: PM-day-style example.

Implement a tiny executable example that proves the doctrine chain end to end.

The example must demonstrate at least one rejected external observation.

Future examples must include:

1. PM-day example.
2. Artifact/job boundary example.
3. Runtime/registry boundary example.

Each example must demonstrate:

- observation
- Evidence
- Admission
- Admission rejection or acceptance
- Transition
- BoundaryState
- Projection
- NextAction
- trace

At least one rejected observation must appear in every example.

Phase 6: Tests.

Add doctrine tests before expanding features.

Phase 7: Debug boundary diagnostics.

Implement FrontierTrace, BoundaryViolation, AuthorityDiagnostic, TransitionDiagnostic, ProjectionDiagnostic, `manager.explain()`, `trace.authority_chain()`, `trace.current_authority()`, and `trace.authority_transfers()`.

Phase 8: Integration examples.

Add PMDayState-style, registry-context-style, and runtime-authority-style examples without taking persistence, scheduler, workflow, or UI ownership.

## Future Tests Must Prove

1. Evidence is not authority until admitted.
2. Rejected Evidence cannot transition BoundaryState.
3. BoundaryState, not job, artifact, or frontend flags, governs NextAction.
4. Projection is derived and read-only.
5. Every blocked Projection has a `reason_code`.
6. The example flow reaches complete through the doctrine chain.
7. There is exactly one NextAction at any time.
8. Boundary violations are inspectable diagnostic objects.
9. Debug traces explain Admission, Transition, BoundaryState, Projection, and NextAction.
10. Flexible BoundaryState attrs do not bypass authority doctrine.
11. External observations cannot affect BoundaryState until admitted.
12. AdmissionResult is inspectable.
13. Rejected Evidence produces diagnostics but no BoundaryState transition.
14. The example demonstrates at least one rejected external observation.
15. AdmissionResult includes admitted, `reason_code`, label or message, Evidence reference, optional Boundary reference, and optional diagnostics.
16. Time-boundary violations can reject Evidence.
17. Workflow progress does not imply operational truth.
18. State transition is treated as a consequence of accepted authority crossing, not the primary model.
19. AuthorityRef cannot be created from raw external state without Admission and Transition.
20. Accepted Evidence can transfer authority.
21. Rejected Evidence cannot transfer authority.
22. BoundaryState exposes current `authority_refs`.
23. `manager.current_authority()` is read-only.
24. `manager.explain_authority()` explains Evidence, AdmissionResult, Transition, Boundary, and AuthorityRef.
25. Authority transfer can be blocked by time-boundary violation.
26. Debug trace identifies attempted override of current authority.

## Acceptance Criteria For First Implementation

The first implementation is accepted only when:

- the package imports as `frontier123`
- `AuthorityStateManager` is the primary public object
- AuthorityRef is first-class doctrine
- object-first usage works
- current authority can be inspected
- authority transfer is represented or explained
- external observations cannot affect BoundaryState until admitted
- AdmissionResult is inspectable
- AdmissionResult includes admitted, `reason_code`, label or message, Evidence reference, optional Boundary reference, and optional diagnostics
- rejected Evidence produces diagnostics but no BoundaryState transition
- no non-goal framework or runtime dependency appears
- pytest covers the doctrine rules
- the PM-day-like example runs
- the PM-day-like example demonstrates at least one rejected external observation
- artifact/job and runtime/registry examples are planned to demonstrate at least one rejected observation each
- debug diagnostics expose boundary violations as objects
- debug traces answer "who is in charge?" as clearly as "why am I blocked?"

## Deferred Decisions

Defer:

- persistence schema
- event bus shape
- scheduler integration
- workflow engine integration
- React adapter
- plugin API
- package rename from `frontier123` to `boundary123`
- promotion rules from authority lens to governing authority

The authority doctrine must stabilize before these decisions.
