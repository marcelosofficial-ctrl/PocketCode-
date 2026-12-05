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

## Completed — Unit 28: D-INT-01 manifest canonicalization and versioning source audit

Audited exact source HEAD 2fc66acc8256748273005af0f4eef9af80af0394. Pinned:
- scripts/request_manifest.py d48941370cfce9d746fa74f0c41dde2b6d349e9b
- scripts/test_request_manifest.py e58becceed4445ae8ab973346a58f4829f7e8daa
- scripts/result_receipts.py fb35c47e5b423f2b56b6631095b24a595b0a8a18
- scripts/test_request_manifest_receipt.py e89733c21c4ed0214d26b3b7e25c2b31e50a71b7
- scripts/test_result_receipts.py 5ddf77b52c3e8419c13e99210a327e0a87d3405e
Compared D-INT-01 register, T1/T2/T6 specification, interoperability contract and traceability matrix.

Created AI_COLLAB/ISSUE1_DINT01_MANIFEST_CANONICALIZATION_VERSIONING_AUDIT_20261204.md (source commit 608b118fbcc4ee7f424317da26af86eee1c86307); indexed in INDEX commit ddacd8e5196ce6a29e73eff9c4562bc2b7eff9cd.

Findings: manifest hashes raw source bytes and an ordered JSON list of input name/length/SHA-256 records; aggregate digest binds source length/digest and input-manifest digest. Input order is significant. There is no schema/canonicalization version, public canonical byte vector, entrypoint/runtime/policy identity or command/effect/attempt identity. Names reject separators and outer whitespace but lack duplicate/case/Unicode/dot-segment/control/length policy; empty source/content accepted; malformed input container/pair behavior is not explicitly validated. Receipt manifest digest is optional; supplied values are syntax-validated and included in receipt fingerprint, but not checked against a manifest reserved to that effect/attempt. Omission preserves legacy receipt hash shape.

D-INT-01 remains OPEN. T1, T2 and T6 remain BLOCKED; dependent T3/T4 semantics remain blocked. No schema or compatibility rule inferred. No code/tests/workflows/IDs changed; tests/CI/device/host execution NOT RUN.

## Next unit — Unit 29

Perform a source-only D-INT-02 attempt creation, reservation, redelivery and correction-authority audit at a freshly pinned HEAD. Inspect the actual attempt/effect reservation seams in scripts/fake_outbox.py and scripts/fake_coordinator.py, the dispatch reconciliation helper and their focused tests. Compare what is allocated versus supplied, how identical-request replay differs from a new attempt, how terminal predecessor and explicit authorization gates work, and whether correction lineage or manifest/effect binding is actually persisted. Map only concrete behavior/gaps to D-INT-02, T2/T3/T4/T6 and LOOP/CASE/OD. Do not create an identity allocator, infer user authorization from booleans, decide command/effect cardinality or correction semantics, edit code/tests, execute tests, or change D-INT-02. Preserve same-attempt receipt predecessor rules and keep dependent tests BLOCKED pending owner decision; no adapter/host proof.
