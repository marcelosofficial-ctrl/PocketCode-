# G2 — direct release-grant lookup identity coverage audit

**Unit:** 141  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `2bb4cfab1e76ea5124a528db112163edb9db8205`  
**Disposition:** exact-source/test inventory only. No source/test edits, test execution or implementation authorization.

## Finding

The public `ResultReceiptStore.get_release_grant` helper rejects lookup requests unless all three identity fields — `request_key`, `principal_id` and `tenant_id` — are non-empty strings after trimming. The focused receipt suite tests successful lookup, principal isolation, tenant isolation and recovery of the latest grant aggregate, but does not directly exercise the helper's invalid-identity guard.

- **VERIFIED source pin:** `scripts/result_receipts.py` — `fb35c47e5b423f2b56b6631095b24a595b0a8a18`.
- **VERIFIED test pin:** `scripts/test_result_receipts.py` — `5ddf77b52c3e8419c13e99210a327e0a87d3405e`.
- **VERIFIED source behavior:** one `all(isinstance(value, str) and value.strip())` guard covers the three lookup arguments and raises `ReceiptConflict("release grant lookup identity is required")` before reading the index.

## Proposed delta — M141-01

**Classification:** deterministic current helper behavior; candidate for later explicitly authorized test-only change.  
**Target:** `ResultReceiptTests` in `scripts/test_result_receipts.py`.

Add a focused table-driven test invoking `get_release_grant` with each identity field independently varied across representative invalid values: `None`, `""`, whitespace-only text, integer `1`, and `True`. Keep the other two fields valid. Each call should raise `ReceiptConflict` with the existing lookup-identity message. Retain the existing valid lookup and principal/tenant isolation controls. Optionally snapshot `release_grants`, `release_grant_events` and `publication_attempts` before the invalid calls and assert they remain unchanged; the helper is read-only, so this is a guard against accidental future side effects, not a durability claim.

## Duplicate and policy boundaries

This is not M139-01: that targets `release_artifact` authorization and timestamp dispositions. It is not M140-01: that targets `ReleaseGrantContractModel.record_progress`. Existing lookup tests establish correct-scope retrieval and cross-principal/tenant misses, not rejection of malformed identity arguments.

Do not infer tenant authentication, authorization, durable lookup, idempotency-key policy, normalization, case folding or identity canonicalization. The helper's in-memory composite key remains a model lookup boundary only.

## Evidence and disposition

- **VERIFIED:** exact branch HEAD, source/test blob pins, public helper guard and neighboring lookup/recovery tests fetched from GitHub.
- **INFERRED:** the proposed invalid-identity vectors are absent from the focused test suite.
- **NOT RUN:** all tests, CI, runtime, browser, device, provider, storage and release-boundary checks.
- **NOT AUTHORIZED:** source/test edits or implementation.

Unit 141 adds one distinct direct lookup-helper test candidate. G2 remains design-only; Issue #1 remains OPEN with seven unchecked acceptance criteria. Next Unit 142: continue exact-head inventory only for independently demonstrated public-helper gaps; avoid M135 and M137–M141 duplicates and keep unresolved policy owner-gated.
