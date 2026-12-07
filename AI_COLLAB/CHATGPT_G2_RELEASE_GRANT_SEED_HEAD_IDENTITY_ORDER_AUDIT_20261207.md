# G2 — ReleaseGrantContractModel.seed_head identity-guard ordering audit

**Unit:** 160  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `345744c292a92ef01f773a77849229c8a821cc3f`  
**Disposition:** exact-head source/test audit; no source/test edits or execution.

## Exact source and test pins

| File | Blob |
|---|---|
| `scripts/release_grant_conformance.py` | `8d41c2052570383eb9388a81fd8d16e38d43dc62` |
| `scripts/test_release_grant_conformance.py` | `3764e975b2bee7a0d16e777f9f7fdbf9106015da` |

## Finding

**VERIFIED (source):** `ReleaseGrantContractModel.seed_head(head)` first constructs `(head.effect_id, head.attempt_id)` and checks dictionary membership in `self.heads`. Only after that lookup does it validate all five identity fields (`effect_id`, `attempt_id`, `receipt_id`, `artifact_id`, `object_version`) as nonblank strings, along with positive non-bool integer revision and nonnegative non-bool integer artifact length. Invalid but hashable identity values reach the existing `ValueError("invalid initial receipt head")` guard. An unhashable effect or attempt value can fail earlier with native `TypeError`, before that guard.

**VERIFIED (focused tests inspected):** `test_seed_head_rejects_boolean_revision_and_non_integer_length` covers invalid revision and length, but no direct invalid identity values. The suite's setUp seeds a valid head; other tests exercise duplicate/current heads indirectly but do not cover malformed unhashable seed identity ordering.

**INFERRED:** a narrow consistency gap exists between the method's explicit string-identity contract and its earlier dictionary-key operation. The test suite was inspected in full for direct `seed_head` coverage; no direct malformed-identity regression was found.

## Proposed M160-01 — seed_head identity validation ordering tests

**Classification:** tests for the already-explicit current guard; separate implementation authorization still required.

1. Exercise unhashable `effect_id` and `attempt_id` values (for example list/dict/set) independently, asserting the established `ValueError("invalid initial receipt head")` rather than an incidental `TypeError`.
2. Include hashable invalid controls (None, empty/whitespace strings and non-string scalars) to pin the same existing rejection.
3. Snapshot `heads` before each rejected call and assert it is unchanged.
4. Retain valid seed and duplicate-valid-identity controls, preserving the existing duplicate-head conflict behavior.
5. Keep revision/length scalar cases distinct; U160 does not redefine those guards.

This proposal does not choose identity coercion, normalization, duplicate semantics, replacement behavior or a new exception taxonomy. It only tests the method's already-present nonblank-string identity predicate before key use. Do not change the model without separate owner authorization.

## Boundaries and evidence

- **VERIFIED:** branch HEAD and exact source/test blob pins.
- **VERIFIED:** identity predicate currently follows tuple construction and dictionary membership.
- **VERIFIED:** focused test file has scalar seed-head tests but no direct malformed-identity tests.
- **NOT RUN:** tests, CI, runtime, browser, device, provider or integration checks.
- **NOT AUTHORIZED:** source/test implementation or test execution. G2 remains design-only; Issue #1 remains OPEN with seven unchecked criteria. WP-09 remains BLOCKED.

**Unit 160 result:** a bounded public-helper guard-ordering gap was identified without duplicating M135–M159 or changing unresolved policy. Next Unit 161: continue exact-head inventory from the committed branch head.
