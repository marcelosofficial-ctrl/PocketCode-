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

## Completed — Unit 29: D-INT-02 attempt creation, redelivery and correction-authority source audit

Audited exact source HEAD ca582347b799a69b728bd9fafcd76a56ad790e47. Pinned:
- scripts/fake_outbox.py bc31c2c241ce898374cbb145963e9fd12150c194; test_fake_outbox.py a99bf56978931af92f8823b6301cdd1ca195cf00
- scripts/fake_coordinator.py 6d1b82b911a46963d571f1b78d5e64eaa816df72; test_fake_coordinator.py bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271
- scripts/dispatch_reconciliation.py 165d141bc6ab47ad9d19d1ba537ab0e3e39aa16d; test_dispatch_reconciliation.py 7bcfa95c5a077b3a5d31825f0db73f593ac4d6a9
- scripts/request_manifest.py d48941370cfce9d746fa74f0c41dde2b6d349e9b; scripts/result_receipts.py fb35c47e5b423f2b56b6631095b24a595b0a8a18; test_result_receipts.py 5ddf77b52c3e8419c13e99210a327e0a87d3405e
Compared D-INT-02 register, interoperability contract, T2/T3/T4/T6 and decision/evidence matrix.

Created AI_COLLAB/ISSUE1_DINT02_ATTEMPT_REDELIVERY_CORRECTION_AUTHORITY_AUDIT_20261204.md (source commit b8b8ac712fa60d4a46fb8eab351e9f662ecad0bc); INDEX entry commit c42683580133f738f300ac5a829b5c1c1122e821.

Findings: effect/attempt IDs, fingerprint and request bytes are caller-supplied; outbox keys reservations by (effect, attempt), exact pair+fingerprint+bytes replay returns prior reservation, changed request conflicts. Lower-level store permits a new attempt only after selected predecessor is terminal and literal True authorization is supplied, but this is an unauthenticated model flag. FakeCoordinator.reserve does not expose that flag, so coordinator composition has no authorized-new-attempt path. Dispatch reconciliation only retries the same attempt under exact final absence or matching active idempotency contract; terminal attempts are not replayed and no IDs are allocated. Fake consumer deduplication is keyed by EffectId+fingerprint, not attempt. No CommandId/cardinality, correction parent, reservation-to-manifest verification or cross-attempt correction lineage exists. Receipt predecessor chain is latest-only and same-effect/same-attempt.

D-INT-02 remains OPEN. T2/T3/T4/T6 remain BLOCKED pending identity ownership, manifest semantics, rerun/correction authorization and lineage. No allocator, auth policy, cardinality or correction relation inferred. No code/tests/workflows/IDs changed; tests/CI/device/host execution NOT RUN.

## Next unit — Unit 30

Perform a source-only cross-audit of the receipt reservation-to-manifest seam and the existing D-INT-01/D-INT-02 dependency documents, then produce a concise owner decision delta map (not a new owner answer). Reconcile Units 26–29 findings against the interoperability contract, D-INT decision register, T1–T9 spec, traceability matrix and owner response packet. Verify that each proposed test remains blocked for the right prerequisite, no source behavior was overstated, and no duplicate T9 assertion is proposed. Identify exact owner answer fields required to unblock T2/T3/T4/T6 and whether the current packet captures the newly confirmed coordinator-wrapper limitation and EffectId-only consumer idempotency. Do not edit contract semantics, decision statuses, test specs, source/tests, PRs or canonical IDs; do not infer answers or execute tests. Source/document audit only.
