# G2 — direct release-authorization scalar coverage audit

**Unit:** 139  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `aad1cfd0ce2f218684a653e795202ffaaa86cad0`  
**Disposition:** exact-source/test inventory only; no source/test edits, test execution or implementation authorization.

## Finding

The public `ResultReceiptStore.release_artifact` helper has explicit runtime guards for literal boolean authorization flags and non-boolean integer timestamps. The active test suite covers ordinary allowed/denied/revoked/expired controls and a malformed `policy_revision=None` authorization, but does not directly exercise the non-boolean scalar branches for `authorized`, `revoked`, `observed_at_ms`, `expires_at_ms`, or the `now_ms` argument.

**VERIFIED source pin:** `scripts/result_receipts.py` — `fb35c47e5b423f2b56b6631095b24a595b0a8a18`.  
**VERIFIED test pin:** `scripts/test_result_receipts.py` — `5ddf77b52c3e8419c13e99210a327e0a87d3405e`.

The helper returns `denied_by_current_authorization` when `authorized` is not literally `bool` or is false; it returns `denied_revoked_authorization` when `revoked` is not literally `bool` or is true. Invalid boolean, non-integer, or negative time inputs return `denied_invalid_authorization`. The separate `reserve_release` method raises `ReceiptConflict` for malformed declared primitive types; this audit targets the direct `release_artifact` result boundary, not that already partially covered reservation path.

## Proposed delta — M139-01

**Classification:** deterministic current helper behavior; candidate for later explicitly authorized test-only change.  
**Target:** `ResultReceiptTests` in `scripts/test_result_receipts.py`.

Add one table-driven direct-helper test using the existing valid artifact/receipt/auth fixture. Vary one field per case and assert the exact disposition plus `content is None`:

- `authorized=1` and `authorized="true"` → `denied_by_current_authorization`.
- `revoked=0` and `revoked="false"` → `denied_revoked_authorization`.
- `observed_at_ms=101.0` and `observed_at_ms="101"` → `denied_invalid_authorization`.
- `expires_at_ms=200.0` and `expires_at_ms="200"` → `denied_invalid_authorization`.
- `now_ms=102.0` and `now_ms="102"` → `denied_invalid_authorization`.

Retain existing literal-boolean, valid-integer, ordinary authorization, revocation and expiry controls. Do not change dispositions, validation order, time semantics or the release contract. This is model-input type coverage only; it does not prove the caller's authorization is authentic or freshly obtained.

## Duplicate and policy boundaries

This does not duplicate M135-04's broad journal/receipt scalar review: it identifies one untested public method's distinct fail-closed return dispositions. It also does not duplicate the existing boolean timestamp test, which exercises receipt creation and report publication rather than `release_artifact` authorization timestamps. Do not add expiry equality/clock-source rules, authorization authenticity, tenant authentication, durable release guarantees, or in-flight transfer/revocation policy.

## Evidence and disposition

- **VERIFIED:** exact branch source/test pins, direct-helper predicates and existing neighboring controls inspected.
- **INFERRED:** proposed scalar cases are absent from the fetched `ResultReceiptTests`.
- **NOT RUN:** all tests, CI, runtime, browser, device, provider, storage and release-boundary checks.
- **NOT AUTHORIZED:** source/test edits or implementation.

Unit 139 adds one narrow direct-release-helper test candidate. G2 remains design-only; Issue #1 remains OPEN with seven unchecked acceptance criteria. Next: Unit 140, continue exact-head inventory only for independent public-helper gaps; do not repeat M135/M137/M138/M139 cases or infer unresolved policy.
