# State, Projection, And NextAction Contract

## Purpose

This contract defines canonical operational truth, safe derived output, and the single governing action at an operational boundary.

`frontier123` is an open-system authority management framework built around admission of external observations.

`frontier123` is a framework for managing authority crossings in open systems.

State transition is one consequence of authority crossing. Authority management is the primary concern.

## BoundaryState

BoundaryState is canonical operational truth at a declared boundary.

BoundaryState records the operational truth resulting from admitted Evidence, legal Transition, and accepted authority crossing.

BoundaryState may contain AuthorityRef objects.

BoundaryState is not frontend state.

BoundaryState is not scheduler state.

BoundaryState is not job state.

BoundaryState is not artifact state.

BoundaryState is not workflow state.

BoundaryState is not cached state.

BoundaryState is not operator assumption.

BoundaryState answers: what is true now at this boundary?

AuthorityRef answers: who or what currently governs this boundary?

## Flexible State Shape

BoundaryState must be flexible and extensible.

Do not force users into rigid enum-only modeling.

BoundaryState must support:

- machine-stable key
- human-readable label
- optional structured attrs
- optional domain context
- optional blockers
- optional active boundary
- optional current authority references

Future shape:

```python
BoundaryState(
    key="waiting_for_position_snapshot",
    label="Waiting for Position Snapshot",
    attrs={
        "slot": "09:30",
        "asof_date": "2026-06-20",
    },
    blockers=[
        Blocker(
            code="MISSING_POSITION_SNAPSHOT",
            label="Missing position snapshot",
        )
    ],
    authority_refs={
        "position_snapshot": None,
    },
)
```

`authority_refs` should be typed conceptually as named AuthorityRef objects, not opaque miscellaneous attrs.

Attrs are extension data.

AuthorityRefs are authority metadata.

Do not collapse AuthorityRef into attrs.

## BoundaryState Requirements

BoundaryState key is machine-stable.

BoundaryState label is human-readable.

Labels may change without breaking contracts.

Attrs are allowed for domain extension.

Attrs do not become authoritative unless contractually declared.

Extensions must not bypass Admission -> Transition.

Blockers must expose stable codes.

Active boundary should be explicit when applicable.

Authority refs should be explicit when applicable.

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

fin123 repository registry identity and context may be represented in BoundaryState attrs after Admission and Transition.

Runtime namespace and runtime truth may be represented in BoundaryState or authority refs through AuthorityStateManager.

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

## Blocker

Blocker represents a known reason progress is blocked.

Blocker must include:

- stable code
- human-readable label
- optional message
- optional boundary reference
- optional source reference

Blocked BoundaryState must expose stable reason or blocker codes.

## Projection

Projection is derived and read-only.

Projection is what UI, API, and reporting can safely consume.

Projection may simplify BoundaryState.

Projection may format BoundaryState.

Projection may expose labels, messages, CTA hints, blockers, diagnostics, and display-safe fields.

Projection cannot invent authority.

Projection cannot mutate BoundaryState.

Projection cannot silently resolve ambiguity.

Every blocked Projection must expose `reason_code` or blocker codes.

Projection may expose diagnostic context, but diagnostics remain derived output, not authority.

UI must consume Projection and NextAction only.

## NextAction

NextAction tells the operator or system what to do next.

Projection and NextAction derive from BoundaryState, not scattered external state.

NextAction is derived only from BoundaryState and Projection.

There must be exactly one governing NextAction at an operational boundary.

NextAction must not be inferred from frontend state, scheduler state, job state, artifact existence, workflow rows, or cached status unless those things were admitted into BoundaryState.

NextAction must explain why it is legal.

NextAction should include:

- key
- label
- enabled or disabled
- `reason_code` if blocked
- blockers if blocked
- boundary name if relevant
- source BoundaryState reference

If no legal action can proceed, the single NextAction must be a blocked action with stable blockers or reason code.

Returning multiple governing next actions at the same boundary is invalid.

Returning no next action at a non-terminal boundary is invalid.
