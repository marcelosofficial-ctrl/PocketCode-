# G2 — coordinator collection/cleanup observation state audit

**Unit:** 146  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `9c4f2b90c3aa7d8e5cddbce95f47f4f52f6f2f58`  
**Disposition:** exact-head source/test coverage audit only. No source/test edits, test execution or implementation authorization.

## Finding

The public `FakeCoordinator.record_collection_observation` helper first requires a live dispatch lease, then accepts only `complete`, `degraded` or `unknown`; other hashable values raise `OutboxConflict("unknown collection state")` before calling the journal append path.

The public `record_cleanup_observation` helper has the same ordering and accepts only `complete`, `failed`, `not_applicable` or `unknown`; other hashable values raise `OutboxConflict("unknown cleanup state")` before journal append.

**Exact source/test pins**
- `scripts/fake_coordinator.py`: `6d1b82b911a46963d571f1b78d5e64eaa816df72`
- `scripts/test_fake_coordinator.py`: `bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271`

## Existing focused coverage

The focused coordinator suite exercises accepted collection values `complete` and `degraded`, and accepted cleanup value `complete`, in receipt/projection scenarios. It also covers multiple collection observations and the projection's reconciliation reason. It does not directly call either public observation helper with an unknown state and assert the exact rejection or absence of journal mutation. The cleanup values `failed`, `not_applicable` and `unknown`, and collection value `unknown`, are not directly exercised as accepted helper inputs in the focused suite.

## Proposed delta M146-01

Add two focused tests, one per public helper:

1. Establish a fresh valid reservation, current lease and dispatching state so the lease guard passes.
2. Table-drive representative unknown hashable strings (for example `""`, `"invalid"` and case-mismatched `"Complete"`).
3. Assert the exact existing `OutboxConflict` message for the relevant helper.
4. Snapshot `journal.events` and `journal.conflicts` before each call and assert both remain unchanged after rejection.
5. Use fresh fixtures for each subtest to avoid event-ID or lease interactions.
6. Add positive controls for every enumerated accepted state: collection `complete/degraded/unknown`; cleanup `complete/failed/not_applicable/unknown`. Assert append disposition and the corresponding projected state.

This is a regression proposal for already explicit enum-like sets and their existing fail-closed behavior. It does not authorize changing either set, adding a new state, or changing error behavior. Do not infer a strict string-type contract: unhashable/non-string inputs are excluded because set-membership may raise a different exception and the current helper does not define a separate type guard.

## Boundaries and status

- No change to lease/fence validity, observation producer labels, event identity, projection precedence, report semantics, D-01..D-04, tenant/source authentication, persistence or cross-process guarantees.
- In-memory journal snapshots establish only this model's local no-append behavior; they are not durability or atomicity proof.
- Source/tests unchanged. Tests, CI, browser, runtime, provider and device checks **NOT RUN**.
- G2 remains design-only and implementation unauthorized. WP-09 remains blocked. Issue #1 remains OPEN with seven unchecked acceptance criteria.

**Unit 146 result:** two specific public-helper rejection paths and their accepted-state partitions are now source-pinned for later authorized tests. Next: Unit 147 exact-head public-helper inventory, avoiding M135–M146 duplication.
