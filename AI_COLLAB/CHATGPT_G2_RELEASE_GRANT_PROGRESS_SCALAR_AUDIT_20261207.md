# G2 — release-grant progress scalar coverage audit

**Unit:** 140  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `c3256fa8c1ed2cb0d33057621df944c1717e2527`  
**Disposition:** exact-source/test inventory only; no source/test edits, test execution or implementation authorization.

## Finding

The public `ReleaseGrantContractModel.record_progress` helper explicitly rejects `bool` and non-`int` values for `progress_bytes`, and rejects values below committed progress or above the pinned artifact length. The focused test suite currently exercises a boolean `now` timestamp, backwards progress and progress beyond artifact length, but does not directly exercise the progress-value type guard.

**VERIFIED source pin:** `scripts/release_grant_conformance.py` — `8d41c2052570383eb9388a81fd8d16e38d43dc62`.  
**VERIFIED test pin:** `scripts/test_release_grant_conformance.py` — `3764e975b2bee7a0d16e777f9f7fdbf9106015da`.

The helper's existing validation raises `ContractConflict` for boolean, non-integer, negative, regressive or over-length progress. The type check deliberately excludes booleans even though Python treats them as integers. The existing monotonic/bounds test covers a regressive integer and an integer above the immutable artifact length; it does not establish the bool/float/string type outcomes.

## Proposed delta — M140-01

**Classification:** deterministic current helper behavior; candidate for later explicitly authorized test-only change.  
**Target:** `ReleaseGrantConformanceTests` in `scripts/test_release_grant_conformance.py`.

Add a focused table-driven test. For each invalid value, create a fresh reserved grant and current worker lease, then call `record_progress(lease, now=1, progress_bytes=value)`:

- `True`, `False` → `ContractConflict` (explicit bool exclusion).
- `1.0`, `"1"` → `ContractConflict` (non-integer values).
- `-1` → `ContractConflict` (below the initial zero progress).

Assert the grant, event and outbox mappings are unchanged after each rejection. Keep a valid integer positive control within the pinned artifact length. Existing timestamp, monotonic-decrease and over-length cases remain unchanged.

## Duplicate and policy boundaries

This is separate from the existing boolean timestamp test and from the existing integer monotonic/upper-bound test. Do not add a new transfer-completion threshold, percentage interpretation, partial-progress policy, progress granularity, timestamp/clock semantics, worker authenticity, durable transaction claim or provider behavior. The model's in-memory mutation behavior is not proof of cross-process atomicity.

## Evidence and disposition

- **VERIFIED:** exact branch source/test pins, direct-helper scalar predicate, and neighboring focused test controls inspected.
- **INFERRED:** proposed progress-value scalar cases and rejection-state assertions are absent from the fetched focused test suite.
- **NOT RUN:** all tests, CI, runtime, browser, device, provider, storage and release-boundary checks.
- **NOT AUTHORIZED:** source/test edits or implementation.

Unit 140 adds one narrow direct release-progress test candidate. G2 remains design-only; Issue #1 remains OPEN with seven unchecked acceptance criteria. Next: Unit 141, continue exact-head inventory without repeating M135/M137/M138/M139/M140 cases or inferring unresolved policy.
