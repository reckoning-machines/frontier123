# Evidence, Admission, And Transition Contract

## Purpose

This contract defines how facts enter the authority layer and how admitted facts become canonical BoundaryState.

`frontier123` is an open-system authority management framework built around admission of external observations.

The contract prevents raw evidence, external rows, artifacts, jobs, UI state, and operator assumptions from becoming operational truth by accident.

## Evidence

Evidence is a fact offered to the system.

Evidence may come from uploads, jobs, artifacts, scheduler rows, workflow rows, frontend clicks, operator actions, APIs, database rows, logs, or external systems.

Evidence may wrap existing project events, rows, objects, API responses, artifacts, jobs, uploads, scheduler records, or runtime objects.

Evidence does not become operational truth merely because it exists.

Evidence must be admitted before it can affect canonical BoundaryState.

Evidence should preserve:

- human-readable name
- source
- payload
- optional kind or key
- optional context
- optional observed ordering or timestamp when useful

Evidence payloads are data, not authority. Existing objects carried in payload or context remain non-authoritative until admitted and transitioned.

## Admission

Admission governs whether Evidence enters the authority layer.

Admission accepts or rejects Evidence.

Every Admission result must be inspectable.

AdmissionResult is first-class doctrine.

In open systems, AdmissionResult is often more important than Transition.

The package must make acceptance and rejection visible.

AdmissionResult must include:

- admitted
- `reason_code`
- label or message
- Evidence reference
- optional Boundary reference
- optional diagnostics

Every rejection must carry:

- stable `reason_code`
- human-readable label or message
- reference to the rejected Evidence

Rejected Evidence cannot transition BoundaryState.

Rejected Evidence may appear in diagnostics. It must not change BoundaryState, Projection, or NextAction except by producing an explicit diagnostic result.

Rejected Evidence produces AdmissionResult and diagnostics, not BoundaryState transition.

## Admission Must Not Infer Authority

Admission must not accept Evidence because:

- a frontend field exists
- a scheduler row says work should run
- a job row is complete
- an artifact exists
- a workflow row is newest
- a cache contains a value
- an API response is recent
- an operator expects it to be true

Admission must be explicit.

## Transition

Transition is the only legal path into BoundaryState.

BoundaryState cannot be mutated directly by UI, scheduler, job, artifact, workflow row, operator assumption, cache, API status, or projection.

A Transition must be based on admitted Evidence or an explicitly declared internal transition rule.

A Transition must include:

- `from_state`
- `to_state`
- `reason_code`
- Evidence reference or internal rule reference
- timestamp or ordering field when needed

A Transition must be inspectable.

A Transition must identify whether it was allowed or blocked.

If blocked, it must expose a stable `reason_code` and human-readable label or message.

## Legal Outcomes

A Transition may:

- produce a new BoundaryState
- produce an explicit no-op state result
- produce a blocked BoundaryState with stable blocker codes
- produce a BoundaryViolation diagnostic

A Transition records an accepted authority crossing.

## Authority Transfer

Many accepted boundary crossings result in authority transfer.

Authority transfer occurs when responsibility for governing operational reality moves from one admitted authority holder to another.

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

A Transition must not silently mutate BoundaryState.

A Transition must not use rejected Evidence.

A Transition must not let attrs, context, authority references, projections, or debug tools bypass Admission.

## Allowed And Rejected Evidence Examples

Allowed only after Admission:

- PMDayState upload event
- artifact availability row
- job completion record
- scheduler handoff record
- runtime namespace observation
- repository identity object
- operator action

Rejected examples:

- job completion without a required artifact reference
- artifact row that does not match the active boundary
- UI click attempting to skip a required BoundaryState
- stale API response pretending to be current truth
- scheduler intent pretending execution occurred
- repository context that lacks a declared authority role

## Reason Codes

`reason_code` values are machine-stable.

Labels and messages are human-readable.

Implementations must not use prose labels as stable control values.
