# Unit 169 — FakeOutboxStore acknowledgement lease/time guard audit

Date: 2026-12-08
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Audited HEAD: 94d0403f1084cff7ec68eac90aaf759c6eddb5e3
Status: DONE — exact-head source/test inventory only.

## Scope

Inspect the public FakeOutboxStore.acknowledge() transition for lease-token and observation-time validation. This is distinct from U161 consumer identity, U167 public collection snapshots, and earlier reservation/claim/reconciliation audits.

## Exact source and test pins

| File | Blob SHA |
|---|---|
| scripts/fake_outbox.py | bc31c2c241ce898374cbb145963e9fd12150c194 |
| scripts/test_fake_outbox.py | a99bf56978931af92f8823b6301cdd1ca195cf00 |

Both files were fetched from the audited branch. No source or test file was changed.

## Current source behavior

FakeOutboxStore._require_current_lease(lease, now=...) explicitly rejects a non-Lease token, bool/non-integer time, and negative time with StaleLease("lease token or observation time is invalid"). mark_dispatching() delegates to that helper.

acknowledge() duplicates part of the lease predicate instead of calling the shared helper. It dereferences lease.effect_id and lease.attempt_id before checking the token type. Its stale predicate rejects a missing/non-dispatching record, attempt/fence/owner mismatch, missing expiry, bool/non-integer time, and now >= lease_expires_at, but it omits now < 0.

Consequently, with a valid current dispatching lease whose expiry is positive, a negative integer now passes the present predicate and can be stored as acknowledged_at. This is directly derivable from the pinned source; it was not executed in this audit. A None or unrelated token can instead raise AttributeError during the initial dereference, unlike the explicit StaleLease rejection in _require_current_lease().

## Existing test coverage

The focused suite covers:
- successful acknowledgement and persistence of its observation timestamp;
- rejection at lease expiry;
- rejection when the same lease is acknowledged a second time after the record is no longer dispatching;
- negative/invalid times for claim() and reconciliation timestamp cases.

It does not directly test negative now on acknowledge(), nor a non-Lease acknowledgement token. The existing positive and expired-lease tests are controls, not coverage of these two input boundaries.

## Proposed delta — M169-01 (owner-gated)

Add focused acknowledgement guard regressions without changing state-machine semantics:

1. Prepare a valid dispatching record and current lease. Call acknowledge(..., now=-1); require the same stale/invalid-lease failure class used by the shared lease validator, and assert the complete stored record remains unchanged.
2. Call acknowledge() with a non-Lease token such as None; require fail-closed StaleLease behavior rather than an incidental attribute exception, with no record mutation.
3. Retain the existing successful and expired-lease cases as controls.

The expectation that acknowledge() should match _require_current_lease() is a consistency-based test proposal, not an owner-approved API/error-contract change. Do not refactor to the shared helper, alter exception messages, add identity normalization, or change acknowledgement timing/lease semantics without authorization. Do not infer a wall-clock monotonicity contract beyond the observed negative-time inconsistency.

## Boundaries and verification

- M169 is a source/test coverage audit only. M169-01 is a proposal, not permission to edit source/tests.
- G2 implementation remains unauthorized; Slice 1 approval does not extend to this model.
- Issue #1 remains OPEN with seven unchecked acceptance criteria.
- Exact branch HEAD and source/test blob pins: VERIFIED by GitHub fetch.
- Existing test coverage: VERIFIED by focused test-file inspection.
- Negative-time runtime reproduction: NOT RUN.
- Tests, CI, browser/runtime, provider, host, device and canonical acceptance: NOT RUN.
- Source/test edits: NONE.

## Resume

Unit 169 complete. Next: Unit 170, continue exact-head public-helper inventory without duplicating M135–M169. Refresh the live branch, queue, and Issue #1 before selecting the next distinct uncovered behavior.
