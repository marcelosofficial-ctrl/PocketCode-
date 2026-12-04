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

## Completed — Unit 27: D-INT-03 current-attempt projection and history source audit

Audited exact source HEAD d67b5d0c068fb4b39173cae79bc6154770fb38af. Read and pinned:
- execution_projection.py f32237c8c5ee5d62b0416b3dd867515ce567c21b; test_execution_projection.py cbd756cce1bc42a6aab0d5c48d8fac6f56cce7c1
- fake_coordinator.py 6d1b82b911a46963d571f1b78d5e64eaa816df72; test_fake_coordinator.py bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271
- fake_outbox.py bc31c2c241ce898374cbb145963e9fd12150c194; test_fake_outbox.py a99bf56978931af92f8823b6301cdd1ca195cf00
- dispatch_reconciliation.py 165d141bc6ab47ad9d19d1ba537ab0e3e39aa16d; test_dispatch_reconciliation.py 7bcfa95c5a077b3a5d31825f0db73f593ac4d6a9
- D-INT decision register, T1–T9 test specification and decision/evidence traceability matrix.

Created AI_COLLAB/ISSUE1_DINT03_CURRENT_ATTEMPT_PROJECTION_HISTORY_AUDIT_20261204.md; source commit 406b21cc4fe71f9fbe84623253aadbb40e877b39; indexed in INDEX commit 97d92930298dad8583b6adbea937bc4ef4e5249f.

Key finding: FakeOutboxStore has a private in-memory per-effect _active_attempt selector. A new attempt can replace it only after the selected predecessor is terminal and new_attempt_authorized is True. This is model behavior, not an owner-defined durable/user-facing current-result policy. Explicit per-attempt projection checks attempt IDs and fences; journal-sequence order governs observations within an attempt; dispatch reconciliation preserves an attempt and never allocates one. No cross-attempt reverse-completion/history view is established. No non-duplicative T5 assertion can be added until D-INT-03 and relevant D-INT-02 semantics are answered.

D-INT-03 remains OPEN; T5 and cross-attempt T9 remain BLOCKED. No code/tests/workflows/IDs/semantics changed; tests/CI/device/host execution NOT RUN.

## Next unit — Unit 28

Perform a source-only D-INT-01 manifest canonicalization and versioning audit at a freshly pinned HEAD. Inspect scripts/request_manifest.py, scripts/test_request_manifest.py, receipt manifest-digest binding in scripts/result_receipts.py and focused receipt tests. Compare actual canonical bytes/digest inputs, input ordering/name validation, optional digest compatibility and test coverage with D-INT-01, T1/T2/T6 and existing LOOP/CASE/OD obligations. Identify only concrete, non-duplicative gaps. Do not invent canonical serialization/version rules, tighten optional receipt binding, edit code/tests, execute tests, or change D-INT-01. Keep dependent tests BLOCKED pending owner decision; no host/adapter proof.
