# G2 — ResultReceiptStore.release_artifact operation allowlist audit

**Unit:** 162  
**Date:** 2026-12-08  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `13c433434266686edf892df5103333079382c8c9`  
**Disposition:** exact-head source/test audit; no source/test edits or execution.

## Exact source and test pins

| File | Blob |
|---|---|
| `scripts/result_receipts.py` | `fb35c47e5b423f2b56b6631095b24a595b0a8a18` |
| `scripts/test_result_receipts.py` | `5ddf77b52c3e8419c13e99210a327e0a87d3405e` |

## Finding

**VERIFIED (source):** `ResultReceiptStore.release_artifact(..., operation=...)` checks the operation after artifact identity, authorization identity/timestamps, receipt freshness and manifest membership. Its operation predicate requires a string in the literal set `{"download", "share"}` and requires the authorization scope to equal `f"artifact:{operation}"`. Any unsupported string, including an empty string, returns `ReleaseResult("denied_scope_mismatch", ...)`; it does not raise or release bytes. The helper does not mutate the receipt or release-grant collections on this path.

**VERIFIED (focused tests inspected):** `test_release_binds_exact_object_version_and_operation_scope` covers a valid operation with a mismatched authorization scope. `test_release_operation_with_unhashable_value_fails_closed` covers a list passed directly to `release_artifact`, expecting `denied_scope_mismatch`, and covers the separate `reserve_release` type guard for a non-string operation. The focused suite does not directly exercise a hashable but unsupported operation string against `release_artifact`.

**INFERRED:** the two-value allowlist is explicit and fail-closed, but direct tests do not pin its rejection of an unsupported string value. This is a narrow coverage gap; source behavior is already deterministic and no policy change is indicated.

## Proposed M162-01 — unsupported operation string regression

**Classification:** tests for the already-explicit operation allowlist; separate implementation authorization is still required.

1. Call `release_artifact` with a valid existing artifact, valid current authorization, matching receipt, and an unsupported string operation (for example `"execute"`). Assert the exact `denied_scope_mismatch` disposition.
2. Include an empty-string operation as a distinct hashable invalid control; retain the existing list/unhashable case.
3. Snapshot release-grant and release-grant-event collections before each rejected call and assert no mutation; confirm no content is returned.
4. Retain valid `download` and `share` controls where already covered, plus the existing wrong-scope case.
5. Optionally pin the `reserve_release` wrapper for an unsupported string: it should surface its existing authorization-denied `ReceiptConflict` and leave grant/event collections unchanged. Do not alter wrapper exception semantics.
6. Do not expand the allowlist, normalize operation strings, coerce types, or change denial taxonomy.

This proposal only pins the current literal allowlist and denial behavior. It does not establish a production authorization boundary or a real delivery operation.

## Boundaries and evidence

- **VERIFIED:** branch HEAD and exact source/test blob pins.
- **VERIFIED:** unsupported operation strings are denied by the existing two-value allowlist after receipt/manifest checks.
- **VERIFIED:** tests cover wrong scope and unhashable operation, but not unsupported hashable operation strings.
- **NOT RUN:** tests, CI, runtime, browser, device, provider or integration checks.
- **NOT AUTHORIZED:** source/test implementation or test execution. G2 remains design-only; Issue #1 remains OPEN with seven unchecked criteria. WP-09 remains BLOCKED.

**Unit 162 result:** one distinct, bounded operation-domain coverage gap identified without duplicating M135–M161 or changing release semantics. Next Unit 163: continue exact-head public-helper inventory, excluding M135–M162.
