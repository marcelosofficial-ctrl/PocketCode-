# G2 — staged artifact write-complete literal-boolean audit

**Unit:** 148  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `115996cfbba8eeb64c3b6aabf01b4c928773ca83`  
**Disposition:** exact-head source/test coverage audit only. No source/test edits, test execution or implementation authorization.

## Finding

The public `ResultReceiptStore.stage_artifact(item)` first requires an `ArtifactInput`, nonblank identity/media fields, a safe logical basename and immutable `bytes` content. It then enforces `type(item.write_complete) is bool`, raising the existing `ReceiptConflict("write_complete must be a literal boolean")` before digest/integrity classification, prior-artifact lookup and any artifact-map mutation. Literal `False` remains a valid input that records a quarantined `partial_write`; literal `True` continues through digest verification.

**Exact source/test pins**
- `scripts/result_receipts.py`: `fb35c47e5b423f2b56b6631095b24a595b0a8a18`
- `scripts/test_result_receipts.py`: `5ddf77b52c3e8419c13e99210a327e0a87d3405e`

## Existing focused coverage

The active test file exercises `write_complete=True` in normal staging, exact replay, digest mismatch and other artifact cases. It exercises `False` in `test_partial_write_is_quarantined`. The listed focused tests contain no direct non-boolean `write_complete` rejection case. Other literal-boolean guards in the journal, coordinator and release authorization are different public inputs and do not cover this method.

## Proposed delta M148-01

Add one focused test for the staged-artifact guard:

1. Use a typed `ArtifactInput` with otherwise valid, unique artifact identity, safe logical name, media type and immutable byte content.
2. Table-drive `1`, `0`, `"true"`, `"false"`, `None` and an empty list as `write_complete`.
3. For each case, assert the exact existing `ReceiptConflict` type and message: `write_complete must be a literal boolean`.
4. Snapshot `store.artifacts` before each call and assert it is unchanged after rejection. Use a unique candidate artifact ID or a fresh store per subtest so an earlier case cannot affect a later one.
5. Retain the existing literal-`True` successful staging and literal-`False` partial-write quarantine tests as positive controls. Do not redefine `False` as invalid.

The source guard is reached only after the typed item and preceding identity/name/content checks. Keep those other fields valid so the test isolates `write_complete`. The snapshot proves only that this in-memory artifact collection is unchanged for the tested rejection.

## Boundaries and status

- No change to the literal-boolean guard, partial-write quarantine, digest comparison, artifact identity/replay, safe-name rules, receipt membership or release authorization.
- Do not infer stricter type policies for other `ArtifactInput` fields or for unrelated booleans.
- No claim of durable transactionality, concurrency safety, provider write completion or production artifact integrity.
- Source/tests unchanged. Tests, CI, browser, runtime, provider and device checks **NOT RUN**.
- G2 remains design-only and implementation unauthorized. WP-09 remains blocked. Issue #1 remains OPEN with seven unchecked acceptance criteria.

**Unit 148 result:** a separate direct public-helper test gap is source-pinned. M148-01 is limited to the existing `stage_artifact` literal-boolean rejection behavior. Next: Unit 149 exact-head inventory, avoiding M135–M148 duplication.
