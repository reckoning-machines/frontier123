# frontier123

Authority over operational reality.

frontier123 is a framework for managing authority crossings in open systems.

`frontier123` is an open-system authority management framework built around admission of external observations.

State is what something says.

Authority is whether it is allowed to govern what happens next.

`frontier123` manages authority crossings across real-world boundaries.

Open systems produce observations.

Observations become Evidence.

Admission decides whether an observation may cross a boundary.

Accepted crossings may transfer authority.

AuthorityRefs identify what currently governs.

BoundaryState records operational truth at a declared boundary.

BoundaryState answers: what is true now at this boundary?

Projection and NextAction expose safe operational consequences.

Most state-management libraries assume a closed world.

Most state-management libraries assume:

```text
State -> Event -> State
```

`frontier123` assumes:

```text
Observation -> Evidence -> Admission -> Authority -> State
```

`frontier123` assumes reality arrives from outside the system.

External systems do not provide truth.

They provide Evidence.

Authority begins at Admission.

`frontier123` manages authoritative operational reality derived from admitted Evidence.

## Five-Minute Understanding

`frontier123` must be easy to understand in 5 minutes and useful in 15 minutes.

A new engineer should understand:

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

## Smallest Useful Example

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

See `examples/pm_day_example.py` for the complete doctrine chain with one rejected observation and one accepted observation.

## Why Admission Exists

Most state-management systems assume events are trusted.

`frontier123` assumes observations arrive from partially trusted external systems.

In open systems, events are not automatically trusted; they are observations seeking admission.

Therefore observations enter as Evidence.

Evidence must be admitted before it can influence operational reality.

Admission is where authority begins.

## Open Systems vs Closed Systems

Many state-management systems assume a closed world.

In a closed world:

```text
State -> Event -> State
```

The system already owns reality.

Events are trusted.

State transitions are local.

Authority is implicit.

`frontier123` is designed for open systems.

Open systems interact with:

- external services
- files
- artifacts
- schedulers
- workers
- operators
- APIs
- databases
- brokers
- third-party platforms

These systems do not provide truth.

They provide observations.

An observation is Evidence.

Evidence is not authority.

Evidence must first be admitted before it can affect operational reality.

Therefore the governing doctrine is:

```text
Evidence -> Admission -> Transition -> BoundaryState -> Projection -> NextAction
```

The Admission boundary exists because open systems must decide which observations are allowed to become operational truth.

## Boundary Domains

`frontier123` exists for systems where authority crosses boundaries across:

1. Time
2. State
3. Workflow

These are first-class boundary categories.

Time boundaries include stale observations, late observations, duplicate observations, out-of-order observations, as-of truth, historical truth, current truth, replay truth, and live truth.

Time changes authority. A valid observation at one point in time may become non-authoritative later. Admission may reject Evidence because of time-boundary violations.

State boundaries include frontend state, scheduler state, workflow state, job state, artifact state, operator state, cached state, projected state, and canonical BoundaryState.

Many objects may have state. Only one object should have authority at a boundary. State does not imply authority. State surfaces may disagree. AuthorityStateManager determines which state governs operational reality.

Workflow boundaries include scheduler intent, worker execution, artifact production, operator upload, operator download, reconciliation, handoff, approval, and completion.

Workflow progress does not imply operational truth. Scheduler intent is not execution. Artifact existence is not completion. Upload existence is not admission. Workflow observations must cross Admission before affecting BoundaryState.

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

## AuthorityRef

AuthorityRef identifies who is in charge at a boundary.

AuthorityRef answers: who or what currently governs this boundary?

AuthorityRef is authority metadata. It is not persistence.

AuthorityRef must be inspectable.

AuthorityRef must have a machine-stable kind.

AuthorityRef must identify the holder.

AuthorityRef should identify the boundary.

AuthorityRef should identify how authority was acquired when known.

AuthorityRef should reference Evidence or Transition when available.

AuthorityRef may live inside BoundaryState `authority_refs`.

AuthorityRef must not be created from raw external state without Admission and Transition.

## Current Authority

Future API sketch:

```python
manager.current_authority()
manager.current_authority(boundary="position_authority")
manager.explain_authority()

trace.current_authority()
trace.authority_chain()
trace.authority_transfers()
```

Current authority reads must be read-only.

Authority explanation must be read-only.

Debug traces must answer "who is in charge?" as clearly as "why am I blocked?"

## State Management vs Authority Management

Traditional state management asks:

"What state are we in?"

`frontier123` asks:

"Who is allowed to say what state we are in?"

State machines model transitions.

`frontier123` models authority crossings.

State transition is one consequence of authority crossing.

Authority management is the primary concern.

## Doctrine

State is a value.

Authority is the right to say that value is true.

A system can have many states:

- frontend state
- job state
- scheduler state
- artifact state
- workflow row state
- cached API state
- operator mental state

But only one object should have authority over operational reality at a boundary.

## Example

A job row says: complete.

An artifact row says: file exists.

The UI says: ready.

The scheduler says: done.

Those are states.

They are not authority.

Authority answers:

Given admitted evidence and legal transitions, what is true now?

And therefore, what is the only legal next action?

Debugging must also answer:

Who is currently in charge?

What object holds authority?

What Evidence admitted that authority?

What Transition transferred that authority?

## Why frontier123 Exists

`frontier123` exists because most bugs happen when systems confuse state with authority.

State says something.

Authority decides whether that something governs.

`frontier123` provides Operational Authority State Management.

The primary public object is `AuthorityStateManager`.

Most systems model state.

`frontier123` models how authority over state is established, maintained, projected, and debugged.

It is useful across PMDayState, execution workflows, artifact pipelines, registry systems, runtime authority systems, ETL pipelines, operational dashboards, and human approval workflows because all of these involve authority crossings across time, state, and workflow boundaries.

## Future Projects

Intentionally still unimplemented for future phases:

- authority history
- workflow semantics
- scheduler and replay support
- persistence
- integrations
- event bus
- plugin architecture
- broader debug authority-chain behavior
