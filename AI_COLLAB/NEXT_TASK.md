# NEXT TASK — PocketCode

Updated 2026-12-04. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`.

## Completed — Unit 26: D-INT-05 artifact provenance and release-evidence source audit

At pinned HEAD `75eb20e0e7de2fd9022a359a83b15140ce814e6d`, inspected:
- `scripts/result_receipts.py` blob `fb35c47e5b423f2b56b6631095b24a595b0a8a18`
- `scripts/test_result_receipts.py` blob `5ddf77b52c3e8419c13e99210a327e0a87d3405e`
- `scripts/release_grant_conformance.py` blob `8d41c2052570383eb9388a81fd8d16e38d43dc62`
- `scripts/test_release_grant_conformance.py` blob `3764e975b2bee7a0d16e777f9f7fdbf9106015da`
- Browser artifact storage recovery and release-grant concurrency/crash contracts; D-INT-05 decision register.

Added `AI_COLLAB/ISSUE1_DINT05_ARTIFACT_PROVENANCE_RELEASE_AUDIT_20261204.md` (1,432 words), source commit `7788fe306d2f2f71908970f94e55576482905730`; INDEX commit `58a05c005ab27eba4d45569c1741d60c21ab11a3`.

Verified existing model coverage: artifact digest/length, immutable ID, partial-write/digest-mismatch quarantine, receipt membership and effect/attempt binding, latest receipt/object-version gating, caller-supplied authorization predicate, grant idempotency/recovery, transfer progress/completion digest, plus separate CAS/crash/fencing/event/outbox reference-model tests.

Concrete gaps/deltas documented: no authenticated ExecutionId/producer-to-bytes provenance; no independent stored-object read-back; model object-version labels are not backend-issued versions; full receipt-head digest/artifact-digest tuple from the browser storage proposal is not represented in the grant models; `ResultReceiptStore.reserve_release` and `ReleaseGrantContractModel.reserve` differ on authorization validation before idempotency replay; transfer completion is not receiver acknowledgement. Existing T9 coverage is preserved; no new assertion is justified until D-INT-05 selects the trusted evidence boundary and relevant policy semantics.

D-INT-05 remains OPEN. T9 provenance-specific tests and adapter/host proof remain BLOCKED. No code/tests/workflows/OD/release semantics/canonical IDs changed; no tests/CI/device/host execution.

## Next unit — Unit 27

Perform a source-only D-INT-03 current-attempt projection and history audit at a freshly pinned HEAD. Trace the actual current-attempt/attempt-fence selection and stale observation handling through `scripts/execution_projection.py`, `scripts/fake_coordinator.py`, `scripts/dispatch_reconciliation.py` and their focused tests. Compare concrete source/test behavior with D-INT-03, T5 and existing LOOP/CASE/OD constraints. Distinguish per-attempt stale-evidence rejection from any global command/effect currentness policy. Identify only non-duplicative gaps; preserve existing IDs and behavior. Do not invent a current-pointer rule, infer ordering from timestamps/arrival, edit code/tests, execute tests, or change D-INT-03. Keep T5 BLOCKED and cross-attempt T9 blocked pending owner decision. No adapter/host proof.
