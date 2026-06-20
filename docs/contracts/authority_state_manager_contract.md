# AuthorityStateManager Contract

## Purpose

`AuthorityStateManager` is the primary public object of `frontier123`.

`frontier123` is an open-system authority management framework built around admission of external observations.

It manages authority over operational state.

It manages authority crossings across real-world time, state, and workflow boundaries.

It is not primarily a state-machine package. It is not a generic state machine. It is not a workflow engine. It is not Redux for Python.

## Public Role

`AuthorityStateManager` owns the object-first API:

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

This shape is doctrine. Future implementation may refine argument names or object construction, but it must preserve object-first, human-readable usage.

## Smallest Useful Example

AuthorityStateManager must support a smallest useful path shaped like:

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

This example is a contract for understandability. It must remain object-first, readable, and free of framework setup.

## Responsibilities

AuthorityStateManager must:

- receive Evidence
- run Admission
- return inspectable AdmissionResult
- reject invalid Evidence with stable reason codes
- apply legal Transition
- hold canonical BoundaryState
- derive Projection
- derive exactly one NextAction at a boundary
- expose current authority reads
- explain authority chains and transfers
- expose explain/debug output
- preserve human-readable names
- preserve machine-stable keys and reason codes
- make boundary violations inspectable

## Lifecycle

The lifecycle is:

```text
receive Evidence
-> run Admission
-> produce AdmissionResult
-> apply Transition
-> hold BoundaryState
-> derive Projection
-> derive NextAction
-> expose current authority
-> explain/debug
```

AuthorityStateManager must make this lifecycle visible through object names, return values, diagnostics, tests, or examples.

## Human-Friendly API

AuthorityStateManager must be obvious to engineers.

It must be understandable in 5 minutes and useful in 15 minutes.

Important objects must expose:

- human-readable name or label
- machine-stable key or code where needed
- inspectable fields
- explicit boundary references when applicable

Users must not have to choose between readable API and stable semantics.

## No Framework Behavior

AuthorityStateManager must not require:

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

It must be usable through normal Python object construction and method calls.

## What It Must Never Do

AuthorityStateManager must never:

- silently infer authority
- mutate BoundaryState from Projection
- accept rejected Evidence
- transition BoundaryState from rejected Evidence
- hide AdmissionResult
- create AuthorityRef from raw external state
- mutate BoundaryState from current-authority reads
- derive governing NextAction from UI state, job state, scheduler state, artifact existence, workflow rows, or cached status unless admitted
- allow multiple governing NextActions at the same Boundary
- hide BoundaryViolation diagnostics
- force migration before value

## Modes Of Use

AuthorityStateManager must support:

- governing authority object
- read-only authority lens
- diagnostic boundary checker
- projection and next-action engine

The same core doctrine applies in every mode.

## AdmissionResult

AdmissionResult is first-class.

In open systems, AdmissionResult is often more important than Transition because it proves whether an external observation earned the right to influence operational reality.

AuthorityStateManager must make every acceptance and rejection visible.

AdmissionResult must include:

- admitted
- `reason_code`
- label or message
- Evidence reference
- optional Boundary reference
- optional diagnostics

Rejected AdmissionResult may produce diagnostics, but it must not transition BoundaryState.

## Current Authority API

AuthorityStateManager must support read-only current authority inspection.

Future API sketch:

```python
manager.current_authority()
manager.current_authority(boundary="position_authority")
manager.explain_authority()
```

`manager.current_authority()` must be read-only.

`manager.explain_authority()` must be read-only.

These calls must not mutate BoundaryState.

They must answer:

- who is currently in charge
- what object holds authority
- what Boundary that authority governs
- what Evidence admitted that authority
- what Transition transferred that authority
- what object attempted to override current authority

## AuthorityRef

AuthorityRef is first-class doctrine.

AuthorityRef helps answer: "Who is in charge here?"

AuthorityRef must be inspectable.

AuthorityRef must have a machine-stable kind.

AuthorityRef must identify the holder.

AuthorityRef should identify the boundary.

AuthorityRef should identify how authority was acquired when known.

AuthorityRef should reference Evidence or Transition when available.

AuthorityRef may live inside BoundaryState `authority_refs`.

AuthorityRef must not be created from raw external state without Admission and Transition.

AuthorityRef is not persistence. It is authority metadata.
