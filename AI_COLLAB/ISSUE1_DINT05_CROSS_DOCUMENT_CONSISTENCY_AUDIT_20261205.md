# Issue #1 — D-INT-05 cross-document consistency audit

**Date:** 2026-12-05  
**Unit:** 49 — source/document cross-audit; NOT IMPLEMENTED / NOT RUN.  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Baseline:** Unit 48 final source audit plus current active-branch source and documents.

## Scope and result

Cross-checked the conceptual contract, D-INT decision register, T1–T9 conformance inventory, deterministic test specification, owner response packet, decision/evidence matrix, prior artifact/release audit and Unit 48 event-to-artifact audit. The central boundary is consistent: D-INT-05 remains OPEN; T9 existing integrity/association coverage is retained; provenance-specific T9 and real adapter/host proof remain BLOCKED / UNKNOWN. Cross-attempt currentness belongs to D-INT-03, not D-INT-05.

The cross-audit found one under-recorded distinction that could otherwise overstate release evidence: the two in-memory grant models have different authorization/idempotency ordering. The register, contract current-mapping, inventory, owner packet, matrix and Unit 48 audit now call out that divergence without selecting policy.

## 1. Event identity is not artifact provenance

Active source pins: `scripts/event_journal.py` `e64d18be`; `scripts/result_receipts.py` `fb35c47e`; tests `scripts/test_event_journal.py` `d30d95e2` and `scripts/test_result_receipts.py` `5ddf77b5`.

- `AuthenticatedProducer` is a supplied value. `_validate_producer` validates dataclass type, nonempty fields, audience and authorized source; it does not verify credentials. The credential fingerprint is not persisted in `JournalEvent`.
- `ArtifactInput` carries bytes and EffectId/AttemptId, not ExecutionId or producer identity. `stage_artifact` hashes the supplied bytes; this establishes digest/length of measured input, not the process that produced it.
- Receipt composition can include artifact manifest entries and journal snapshots, but shared effect/attempt labels and journal watermarks/conflict sequences do not bind producer identity to artifact bytes.
- Existing event identity/replay tests and artifact digest/membership/quarantine/version tests exercise distinct model paths. They do not prove producer-to-byte linkage.

## 2. Release-grant model divergence — do not collapse the evidence

Active source pins: `scripts/result_receipts.py` `fb35c47e`; `scripts/release_grant_conformance.py` `8d41c205`; `scripts/test_release_grant_conformance.py` `3764e975`.

- `ResultReceiptStore.reserve_release` validates authorization field types and principal/tenant, computes exact request identity, then returns an existing exact-key grant before invoking `release_artifact` again. The source comment describes recovery after a lost reservation response; the original authorization provenance remains on the grant. `start_release_transfer` accepts only a grant ID and does not re-evaluate authorization.
- `ReleaseGrantContractModel.reserve` checks `auth_allowed`, principal/tenant, operation and exact effect/attempt/receipt/artifact/object-version scope before idempotency lookup. `test_unauthenticated_replay_is_rejected_before_idempotency_lookup` verifies this model rule.
- These are intentionally distinct in-memory models, not evidence of real policy authentication, revocation freshness, safe resume after revocation or an owner-approved replay policy. Do not describe “release authorization tests” as one unified guarantee.

A second model-to-proposal delta remains documented in the prior Unit 48 release audit: the ResultReceiptStore grant pins receipt ID/object version but not the full receipt revision/hash and artifact digest/length tuple; the separate CAS model pins receipt revision, artifact ID, object version and length, but not receipt/artifact digests in its receipt-head/fingerprint. The proposed browser-storage contract is not implemented by either model. Keep this delta owner-controlled; do not infer a storage schema or change OD-02..OD-08.

## 3. Cross-document reconciliation

- **Conceptual contract:** digest/integrity is not producer origin; artifact lifecycle requires read-back and fresh authorization as proposed obligations, not current host capability. Release model parity note added to current mapping.
- **Decision register:** D-INT-05 still owns trusted execution-to-byte evidence, measurement/read-back, partial-write/quarantine/version behavior and release freshness. D-INT-03 alone gates cross-attempt currentness; T6 remains D-INT-01/02 plus T2.
- **Conformance inventory and T1–T9 spec:** T9 existing integrity coverage retained; only confirmed provenance association may be added after D-INT-05. Host process binding, durable read-back and real authorization remain separate.
- **Owner packet:** A (authenticated runner manifest), B (coordinator-observed authenticated stream) and C/defer remain unchanged. Neither caller digest nor model association proves origin. Owner still decides trust anchor, measurement/read-back and release policy.
- **Decision/evidence matrix:** source/test evidence now distinguishes event identity from artifact bytes and records release replay-order divergence. No test execution or gate change.
- **Prior release audit:** retains receipt-head/digest delta and grant-model parity details. Unit 48 audit now explicitly cross-references those distinctions.

## 4. Disposition and non-actions

D-INT-01..05 remain OPEN. T1–T7 remain blocked under their existing decisions; T8 baseline remains independent/not captured and golden assertions D-INT-04-gated; T9 integrity coverage is retained, cross-attempt currentness remains D-INT-03-gated, and provenance extension remains D-INT-05-gated. Issue #1 remains OPEN with seven acceptance criteria unchecked; C0 BLOCKED / INCOMPLETE.

No owner choice, canonical ID, OD rule, source code, test, workflow, PR, runtime/provider/host/storage/transport selection or authorization changed. No tests, CI, device, host or live release actions were run. PR #2/#3/#4 untouched. Preserve LOOP-01..14, CASE-01..16, D-IDs, OD-01..13 and the Pyodios no-rerun rule.
