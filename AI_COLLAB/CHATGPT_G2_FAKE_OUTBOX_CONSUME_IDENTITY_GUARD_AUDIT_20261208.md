# G2 — FakeOutboxStore.consume identity-guard coverage audit

**Unit:** 161  
**Date:** 2026-12-08  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `4fa54f08a6ae94300732224b8ce86fdbde38a45b`  
**Disposition:** exact-head source/test audit; no source/test edits or execution.

## Exact source and test pins

| File | Blob |
|---|---|
| `scripts/fake_outbox.py` | `bc31c2c241ce898374cbb145963e9fd12150c194` |
| `scripts/test_fake_outbox.py` | `a99bf56978931af92f8823b6301cdd1ca195cf00` |

## Finding

**VERIFIED (source):** `FakeOutboxStore.consume(effect_id, request_fingerprint, provider_reference)` checks all three arguments with the existing predicate `isinstance(value, str) and value.strip()`. If any field fails, it raises `ValueError("consumer identity fields must be non-empty strings")`. The guard executes before reading `_consumer_receipts`, so malformed identities cannot reach the dictionary lookup or receipt mutation. It preserves the exact supplied valid strings; no trimming or normalization is performed.

**VERIFIED (focused tests inspected):** the focused suite directly covers first delivery (`accepted`), exact same-effect/same-fingerprint replay (`duplicate`, preserving the first provider reference), and same-effect/changed-fingerprint conflict. It does not directly call `consume` with malformed identity fields. Other malformed-type tests in this suite target lease/time paths, not the consumer helper.

**INFERRED:** the existing guard is explicit and fail-closed, but its three-argument rejection contract has no direct regression pin. Since all invalid inputs are rejected before receipt lookup/mutation, a narrow test matrix can assert both the established exception and unchanged consumer receipt state without choosing new policy.

## Proposed M161-01 — consumer identity guard tests

**Classification:** tests for the already-explicit current guard; separate implementation authorization is still required.

1. Exercise each argument position independently with `None`, empty and whitespace-only strings, non-string scalars (including booleans), and unhashable containers. Assert the exact existing `ValueError("consumer identity fields must be non-empty strings")`.
2. Include mixed cases where two fields are valid and the third is invalid, so each position is independently shown to be guarded.
3. Snapshot the consumer receipt mapping before each rejected call and assert it remains unchanged. Include both an empty-store case and a case after one valid receipt exists.
4. Retain the current valid first-delivery, duplicate-delivery and changed-fingerprint controls. Confirm the original provider reference remains authoritative on duplicate delivery.
5. Do not add coercion, trimming, normalization, alternate exception classes, new deduplication scope or changed conflict behavior.

The proposal pins the existing nonblank-string contract only. It does not imply that this in-memory fake is a production idempotency or security boundary.

## Boundaries and evidence

- **VERIFIED:** branch HEAD and exact source/test blob pins.
- **VERIFIED:** all three identity arguments are guarded before receipt lookup and mutation.
- **VERIFIED:** focused tests cover accepted, duplicate and changed-fingerprint paths, but not malformed consumer identity fields.
- **NOT RUN:** tests, CI, runtime, browser, device, provider or integration checks.
- **NOT AUTHORIZED:** source/test implementation or test execution. G2 remains design-only; Issue #1 remains OPEN with seven unchecked criteria. WP-09 remains BLOCKED.

**Unit 161 result:** one distinct, bounded public-helper guard-coverage gap identified without duplicating M135–M160 or changing semantics. Next Unit 162: continue exact-head public-helper inventory, excluding M135–M161.
