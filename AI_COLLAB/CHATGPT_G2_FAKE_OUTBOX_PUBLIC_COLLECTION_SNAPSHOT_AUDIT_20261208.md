# Unit 167 — FakeOutboxStore public collection snapshot audit

Date: 2026-12-08  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Audited HEAD: `320f82e05142f267b96d81db9113eb5dc89aae77`  
Status: DONE — source/test inventory only; G2 implementation remains unauthorized.

## Scope

Continue the exact-head public-helper inventory without repeating M135–M166. This pass examines the public `FakeOutboxStore.records` collection view. It does not change the fake outbox's state machine, reservation semantics, delivery behavior, persistence model, or any production boundary.

## Exact source and test pins

| File | Audited blob SHA |
|---|---|
| `scripts/fake_outbox.py` | `bc31c2c241ce898374cbb145963e9fd12150c194` |
| `scripts/test_fake_outbox.py` | `a99bf56978931af92f8823b6301cdd1ca195cf00` |

Both files were fetched from the audited branch at `320f82e05142f267b96d81db9113eb5dc89aae77`. No source or test file was edited.

## Source-grounded behavior

- `FakeOutboxStore.records` is a read-only property returning `tuple(self._records.values())` (source lines 73–75).
- The tuple is newly constructed for each property access. It is a shallow collection snapshot of the dictionary's current values, preserving dictionary insertion order.
- `OutboxRecord`, `Reservation`, and `Lease` are frozen dataclasses (source lines 21–54). Their fields are scalar strings/integers/optional values or immutable `bytes`; the records exposed through this property do not contain mutable nested collections.
- Store transitions replace immutable `OutboxRecord` values in `_records`, rather than mutating an existing record in place. For example, `claim()` installs a replacement with leased state, and `mark_dispatching()` installs another replacement with dispatching state.
- Therefore a previously returned tuple retains its original record objects and state values after a later transition; a subsequent property access reflects the new dictionary values.
- The property is an in-memory observation only. It is not a durable snapshot, synchronization primitive, transaction boundary, or production security guarantee.

## Existing test coverage

The focused test module has only two direct references to `.records`, both checking `len(self.store.records) == 1` in reservation/idempotency and crash-before-commit tests. It does not retain a tuple returned by the property across a later transition, compare old and fresh views, or assert that a prior record object remains the same immutable value after replacement.

Existing tests separately exercise reservation, lease claim, dispatch-intent transition, crash recovery, fencing, reconciliation, acknowledgement, and consumer deduplication. Those state-machine tests do not establish the retained-public-view contract.

## Gap and proposed test delta (owner-gated)

**M167-01 — retained `records` tuple stability across replacement transitions**

A single focused regression could:

1. Capture `empty_view = store.records` before reservation.
2. Reserve the existing fixture effect/attempt and capture `pending_view = store.records`; assert one pending record.
3. Claim the reservation and capture `leased_view = store.records`; assert the fresh view reports leased.
4. Mark that lease dispatching and capture `dispatching_view = store.records`; assert the fresh view reports dispatching.
5. Assert the earlier empty tuple remains empty, the pending tuple still contains the original pending record, and the leased tuple still contains the leased record after the later replacement.
6. Assert the latest view contains the same reservation identity with dispatching state, and that repeated property access returns a distinct tuple object.

Use existing deterministic test fixtures and legal transition times. Keep assertions limited to the public collection contract and already-established state transitions. No new state or policy should be introduced.

This is distinct from M165-01 (release-grant/event collection views) and M166-01 (EventJournal event/conflict collection views). It closes one public-helper inventory gap rather than repeating the prior domains.

## Authorization and decision boundaries

- M167-01 is a proposal, **not authorization** to edit `scripts/fake_outbox.py` or `scripts/test_fake_outbox.py`.
- No production persistence, cross-process consistency, thread-safety, locking, provider behavior, delivery guarantees, or security claims follow from this in-memory tuple property.
- Do not broaden this test into changes to `get()`, reservation identity, attempt selection, fencing, reconciliation, or consumer semantics.
- G2 implementation remains unauthorized; Slice 1 approval does not authorize G2 changes.
- Issue #1 remains OPEN with seven unchecked acceptance criteria. This audit supplies no execution-host, runtime, backend, device, security, or canonical acceptance evidence.

## Verification record

- Branch and audited HEAD: VERIFIED — `320f82e05142f267b96d81db9113eb5dc89aae77`.
- Source/test blob pins: VERIFIED by GitHub file fetch.
- Existing direct `.records` references: VERIFIED — two length-only assertions; no retained-view assertion.
- Proposed test: NOT IMPLEMENTED.
- Tests and CI: NOT RUN.
- Browser, runtime, provider, device, host, deployment, and canonical acceptance: NOT RUN.
- Source/test changes: NONE.

## Resume

Unit 167 is complete. Next: Unit 168, continue the exact-head public-helper inventory without duplicating M135–M167. Fetch the live branch, continuity files, and Issue #1 before selecting the next uncovered helper.
