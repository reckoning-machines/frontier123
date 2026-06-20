# frontier123 Core Contract

Package name: `frontier123`

Alternative name to preserve in docs: `boundary123`

Primary public object: `AuthorityStateManager`

## Category

`frontier123` provides Operational Authority State Management.

frontier123 is a framework for managing authority crossings in open systems.

`frontier123` is an open-system authority management framework built around admission of external observations.

It does not merely manage state. It manages authority crossings across real-world boundaries.

More precisely, it manages authoritative operational reality derived from admitted Evidence.

Open systems produce observations.

Observations become Evidence.

Admission decides whether an observation may cross a boundary.

Accepted crossings may transfer authority.

AuthorityRefs identify what currently governs.

BoundaryState records operational truth.

Projection and NextAction expose safe operational consequences.

React manages screens.

`frontier123` manages operational reality.

## Ease Of Use

`frontier123` must be easy to understand in 5 minutes and useful in 15 minutes.

A new engineer must be able to understand:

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

The implementation must preserve a smallest useful path from Evidence to AdmissionResult to BoundaryState to Projection to NextAction to trace.

## Production Thesis

State bugs are often authority bugs.

Most systems eventually scatter authority across frontend state, backend status flags, workflow rows, scheduler rows, job state, artifact state, operator assumptions, cached projections, and stale API responses.

Then nobody knows which object is authority.

`frontier123` exists to make that impossible.

It exists for systems where "what is true now?" and "what should happen next?" must be derived from admitted evidence and canonical state, not guessed from scattered rows and flags.

The deeper problem: deciding whether an upload, artifact, scheduler row, worker completion, reconciliation result, or position snapshot had earned the right to become truth.

## Why Admission Exists

Most state-management systems assume events are trusted.

Most state-management libraries assume:

```text
State -> Event -> State
```

`frontier123` assumes:

```text
Observation -> Evidence -> Admission -> Authority -> State
```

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

### Time Boundaries

Time boundaries include:

- stale observations
- late observations
- duplicate observations
- out-of-order observations
- as-of truth
- historical truth
- current truth
- replay truth
- live truth

Examples:

- worker completed yesterday
- artifact produced for wrong date
- upload arrives after deadline
- replay event arrives during live execution
- observation is older than current authority

Time changes authority.

A valid observation at one point in time may become non-authoritative later.

Admission may reject Evidence because of time-boundary violations.

### State Boundaries

State boundaries include:

- frontend state
- scheduler state
- workflow state
- job state
- artifact state
- operator state
- cached state
- projected state
- canonical BoundaryState

Many objects may have state.

Only one object should have authority at a boundary.

State does not imply authority.

State surfaces may disagree.

AuthorityStateManager exists to determine which state governs operational reality.

### Workflow Boundaries

Workflow boundaries include:

- scheduler intent
- worker execution
- artifact production
- operator upload
- operator download
- reconciliation
- handoff
- approval
- completion

Workflow progress does not imply operational truth.

Scheduler intent is not execution.

Artifact existence is not completion.

Upload existence is not admission.

Workflow observations must cross Admission before affecting BoundaryState.

## State Management vs Authority Management

Traditional state management asks:

"What state are we in?"

`frontier123` asks:

"Who is allowed to say what state we are in?"

State machines model transitions.

`frontier123` models authority crossings.

State transition is one consequence of authority crossing.

Authority management is the primary concern.

## Governing Doctrine

The only legal authority chain is:

```text
Evidence -> Admission -> Transition -> BoundaryState -> Projection -> NextAction
```

In package objects:

```text
Evidence -> Admission -> Transition -> BoundaryState -> Projection -> NextAction
```

No phase may silently skip, merge with, or infer across another phase.

## Core Vocabulary

The core object vocabulary is:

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

These names are product doctrine. Future implementation may add helpers, but it must not hide these concepts behind a generic state machine, workflow engine, or React-like state manager.

## Why AuthorityStateManager

The primary object is `AuthorityStateManager` because the package manages authority over operational state.

The name must prevent the package from drifting into:

- generic state management
- workflow orchestration
- scheduler control
- frontend state mirroring
- event sourcing
- persistence ownership

`AuthorityStateManager` is the object that receives Evidence, runs Admission, applies Transition, holds BoundaryState, derives Projection, derives exactly one NextAction, and explains boundary failures.

In open systems, AdmissionResult is often more important than Transition because it makes acceptance and rejection visible before state machinery is allowed to run.

## Authority Rules

Evidence is not authority.

Admission governs whether Evidence enters the authority layer.

Rejected Evidence cannot transition BoundaryState.

Transition is the only legal path into BoundaryState.

BoundaryState is canonical operational truth at a declared boundary.

BoundaryState records the operational truth resulting from admitted Evidence, legal Transition, and accepted authority crossing.

BoundaryState may contain AuthorityRef objects.

BoundaryState answers: what is true now at this boundary?

AuthorityRef answers: who or what currently governs this boundary?

Projection is derived and read-only.

Projection and NextAction derive from BoundaryState, not scattered external state.

Boundary is first-class because boundaries are where authority confusion occurs.

Debugging is core product value, not an afterthought.

AdmissionResult is first-class. It must expose whether Evidence was admitted, why it was accepted or rejected, and which boundary was involved when applicable.

AdmissionResult must include:

- admitted
- `reason_code`
- label or message
- Evidence reference
- optional Boundary reference
- optional diagnostics

## AuthorityRef

AuthorityRef helps answer: "Who is in charge here?"

AuthorityRef is authority metadata. It is not persistence.

AuthorityRef must be inspectable.

AuthorityRef must have a machine-stable kind.

AuthorityRef must identify the holder.

AuthorityRef should identify the boundary.

AuthorityRef should identify how authority was acquired when known.

AuthorityRef should reference Evidence or Transition when available.

AuthorityRef may live inside BoundaryState `authority_refs`.

AuthorityRef must not be created from raw external state without Admission and Transition.

Attrs are extension data.

AuthorityRefs are authority metadata.

Do not collapse AuthorityRef into attrs.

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

## Human And Machine Semantics

Human-friendly names are first-class:

- manager name
- evidence name
- state label
- boundary label
- next action label
- blocker label
- diagnostic summary

Machine-stable values are also first-class:

- state key
- evidence kind or key when needed
- `reason_code`
- blocker code
- boundary key
- next action key

Names and labels are for humans. Keys and reason codes are for machines. Important objects must preserve both.

## Integration Philosophy

`frontier123` must be easy to plug into existing systems in seconds.

It must be usable as:

- a governing authority object
- a read-only authority lens
- a diagnostic boundary checker
- a projection and next-action engine

It must accept existing project events, rows, objects, API responses, artifacts, jobs, uploads, and scheduler records as Evidence or context.

It must not require migration before value.

It must first help expose authority boundaries before owning authority.

Target integrations:

- PMDayState maps uploads, events, and artifacts into Evidence.
- execution workflows map handoffs, approvals, completions, and reconciliation into Evidence.
- artifact pipelines map artifact production and availability into Evidence.
- fin123 repository registry maps repository identity and context into BoundaryState attrs.
- runtime state authority exposes namespace and runtime truth through AuthorityStateManager.
- ETL pipelines map extract, transform, load, validation, and replay observations into Evidence.
- operational dashboards consume Projection and NextAction.
- human approval workflows map approvals and rejections into Evidence.
- UI consumes Projection and NextAction only.
- debug tools expose BoundaryViolation objects without requiring existing tables to be replaced first.

These systems involve authority crossings across time, state, and workflow boundaries.

## Non-Goals

`frontier123` is not:

- a workflow engine
- a scheduler
- a database
- an ORM
- a React integration
- an async runtime
- a plugin framework
- a service container
- a global registry
- a decorator framework
- an event bus
- Redux for Python
- a generic state machine library
- an event sourcing framework
- primarily a state-machine package

State machines model transitions. `frontier123` models authority crossings. State transition is one consequence of authority crossing.

The package must not require:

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

## Minimalism

The doctrine layer must stay small enough to audit.

The first implementation must follow the docs. It must not create package code, tests, pyproject metadata, persistence, scheduler hooks, UI adapters, or integration machinery until the plan calls for them.
