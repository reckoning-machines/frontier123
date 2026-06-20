# Authority Boundary Contract

## Purpose

This contract defines where authority is allowed to live and how authority confusion is exposed.

`frontier123` is an open-system authority management framework built around admission of external observations.

`frontier123` is a framework for managing authority crossings in open systems.

Boundary is first-class because boundaries are where production systems lose track of operational truth.

`frontier123` manages authority crossings across real-world boundaries.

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

## Boundary

A Boundary is a named authority seam.

Examples:

- upload boundary
- job completion boundary
- artifact availability boundary
- scheduler handoff boundary
- UI CTA boundary
- runtime namespace boundary
- repository identity boundary
- current book authority boundary
- execution handoff boundary

Boundaries must be explicit.

Boundary names and labels must be human-readable.

Boundary keys must be machine-stable when used for tests, branching, or integration.

## Authority Ownership

Authority belongs to the object that has passed through the doctrine chain:

```text
Evidence -> Admission -> Transition -> BoundaryState -> Projection -> NextAction
```

External systems may provide Evidence or context. They do not become frontier123 authority merely because they contain rows, flags, statuses, or artifacts.

UI, scheduler, jobs, artifacts, workflow rows, cached API responses, and operator assumptions are diagnostics or Evidence until admitted.

## Boundary Crossing Doctrine

External observations are attempts to cross boundaries.

Evidence represents an attempted crossing.

Admission decides whether the crossing is legal.

Transition records an accepted crossing.

BoundaryState records the operational truth resulting from admitted Evidence, legal Transition, and accepted authority crossing.

BoundaryState answers: what is true now at this boundary?

AuthorityRef answers: who or what currently governs this boundary?

Projection and NextAction expose safe operational consequences.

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

## Boundary Violations

Boundary violations must be inspectable objects.

Diagnostic output must identify:

- which object had authority
- which object tried to pretend it had authority
- which AuthorityRef currently governs the boundary
- what boundary was violated
- what transition was blocked or allowed
- the stable `reason_code`
- the human-readable summary

Exceptions may exist, but vague exceptions alone are not sufficient.

## Target Integration Boundaries

PMDayState can map uploads, events, and artifacts into Evidence.

Execution workflows can map scheduler intent, worker execution, handoffs, approvals, and completion into Evidence.

Artifact pipelines can map artifact production and artifact availability into Evidence.

fin123 repository registry can map repository identity and context into BoundaryState attrs.

runtime state authority can expose namespace and runtime truth through AuthorityStateManager.

ETL pipelines can map extract, transform, load, validation, and replay observations into Evidence.

Operational dashboards consume Projection and NextAction only.

Human approval workflows can map approval and rejection observations into Evidence.

UI consumes Projection and NextAction only.

Debug tools expose BoundaryViolation objects without requiring existing tables to be replaced first.

These integrations must not require migration before value.

These integrations work because they all involve authority crossings across time, state, and workflow boundaries.

## Beside-The-System Adoption

`frontier123` is not replacing existing systems on day one.

It should first sit beside them and make authority boundaries visible.

It may operate as:

- read-only authority lens
- diagnostic boundary checker
- projection and next-action engine
- governing authority object after certification

Promotion from authority lens to governing authority must be explicit.

The package must wrap existing authority seams without forcing immediate ownership of persistence, schedules, workflows, UI state, or database tables.

## Caller Contract

Callers may:

- wrap existing rows or objects as Evidence
- provide context
- define Admission rules
- define legal Transitions
- expose BoundaryState
- return Projection and NextAction to UI or API
- use explain/debug to find authority confusion

Callers must not:

- mutate BoundaryState directly from UI
- treat job state as operational truth without Admission and Transition
- treat artifact existence as BoundaryState
- derive NextAction from frontend state
- let scheduler intent pretend execution occurred
- let repository identity context become authority without a declared boundary
- let raw external state create or update AuthorityRef

## No Framework Lock-In

Boundary management must not require:

- framework base classes
- decorators
- global registry
- service container
- plugin framework
- event bus
- database ownership
- scheduler ownership
