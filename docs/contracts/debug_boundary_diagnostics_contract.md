# Debug Boundary Diagnostics Contract

## Purpose

Debugging is core product value.

`frontier123` is an open-system authority management framework built around admission of external observations.

The debug doctrine exists because authority failures are usually hidden behind vague state bugs.

Debug output must make boundary errors obvious.

Debug output must make authority crossings across time, state, and workflow boundaries visible.

## Required Debug Objects

The required debug objects are:

- FrontierTrace
- BoundaryViolation
- AuthorityDiagnostic
- TransitionDiagnostic
- ProjectionDiagnostic

These objects are part of the core package, not optional tooling.

## Required Debug Questions

Debug output must answer:

- What Evidence arrived?
- Where did it come from?
- Was it admitted?
- What AdmissionResult was produced?
- If rejected, why?
- What Transition was attempted?
- Was the Transition allowed?
- What BoundaryState existed before?
- What BoundaryState exists now?
- What Projection was produced?
- What NextAction was derived?
- Which object had authority?
- Which object tried to pretend it had authority?
- What Boundary was violated?
- What boundary domain was involved?
- What AuthorityRef currently governs the boundary?
- How was authority acquired?
- Was authority transferred?
- From whom?
- To whom?
- Which Evidence and Transition support the transfer?
- What object attempted to override current authority?
- What is the stable `reason_code`?
- What should the operator or system do next?

## FrontierTrace

FrontierTrace records the authority chain.

It must be inspectable and must support timeline-style explanation.

Future API sketch:

```python
trace = manager.explain()

trace.summary()
trace.timeline()
trace.boundary_violations()
trace.next_action_reason()
trace.current_authority()
trace.authority_chain()
trace.authority_transfers()
```

This shape is doctrine. Future implementation may refine output formats, but it must preserve these debugging capabilities.

## BoundaryViolation

BoundaryViolation represents an object trying to act outside its authority.

It must identify:

- violated boundary
- object with authority
- object pretending to have authority
- blocked or allowed transition
- stable `reason_code`
- human-readable summary
- relevant Evidence, BoundaryState, Projection, or NextAction references

Boundary violations should be explicit objects, not vague exceptions only.

Exceptions may exist, but they should wrap or reference diagnostic objects.

## AuthorityDiagnostic

AuthorityDiagnostic explains authority ownership.

It must identify what object currently has authority and why.

It must identify non-authoritative objects that attempted to govern BoundaryState, Projection, or NextAction.

It must identify the AuthorityRef currently governing the boundary when available.

It must explain how authority was acquired.

It must explain whether authority was transferred, from whom, and to whom.

## TransitionDiagnostic

TransitionDiagnostic explains a Transition attempt.

It must identify:

- Transition attempted
- from_state
- to_state if allowed
- blocked result if blocked
- Evidence reference or internal rule reference
- AuthorityRef updates when transfer occurs
- stable `reason_code`
- human-readable label or message

Every transition attempt can produce or appear in a trace.

## ProjectionDiagnostic

ProjectionDiagnostic explains Projection derivation.

It must identify:

- source BoundaryState
- produced Projection
- blockers
- blocked reason codes
- display-safe fields
- any ambiguity that could not be resolved

Every blocked Projection must expose blockers.

## Debug Doctrine

Every Admission has an inspectable result.

Every AdmissionResult exposes acceptance or rejection.

Every rejected Evidence item has a stable `reason_code`.

Every Transition attempt can produce a trace.

Every blocked Projection exposes blockers.

Every NextAction can explain why it is the only legal action.

Every debug trace must answer "who is in charge?" as clearly as "why am I blocked?"

Debug methods for current authority and authority explanation must be read-only.

Diagnostics must be both human-readable and machine-stable.

Debug tools must not mutate BoundaryState.

Debug output must be useful before database migration, table replacement, scheduler changes, or UI rewrites.
