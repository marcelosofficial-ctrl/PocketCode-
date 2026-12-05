# Issue #1 — Units 26–29 interoperability owner-decision delta audit

**Date:** 2026-12-04  
**Status:** Source/document cross-audit; D-INT-01..05 remain OPEN; no owner answer inferred. NOT IMPLEMENTED / NOT RUN.  
**Audited branch HEAD:** `478e478488be4b71c2505ad177f0e9f2cbbc8c08`

## 1. Scope and source baseline

Reconciled the interoperability contract, D-INT decision register, T1–T9 specification, decision/evidence traceability matrix, owner response packet and Unit 23 packet audit against Units 26–29. Rechecked the exact receipt, manifest, outbox and coordinator seams.

Source pins:
- `request_manifest.py` `d48941370cfce9d746fa74f0c41dde2b6d349e9b`; `test_request_manifest_receipt.py` `e89733c21c4ed0214d26b3b7e25c2b31e50a71b7`.
- `result_receipts.py` `fb35c47e5b423f2b56b6631095b24a595b0a8a18`; `test_result_receipts.py` `5ddf77b52c3e8419c13e99210a327e0a87d3405e`.
- `fake_outbox.py` `bc31c2c241ce898374cbb145963e9fd12150c194`; `test_fake_outbox.py` `a99bf56978931af92f8823b6301cdd1ca195cf00`.
- `fake_coordinator.py` `6d1b82b911a46963d571f1b78d5e64eaa816df72`; `test_fake_coordinator.py` `bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271`.
- `dispatch_reconciliation.py` `165d141bc6ab47ad9d19d1ba537ab0e3e39aa16d`; `test_dispatch_reconciliation.py` `7bcfa95c5a077b3a5d31825f0db73f593ac4d6a9`.

## 2. Reconciled owner-decision and test gates

| Decision | Unit 26–29 delta | Test disposition |
|---|---|---|
| **D-INT-01 manifest/version** | Unit 28 confirms ordered source/input digest construction, but no schema/canonicalization version, complete semantic fields or public canonical-byte vectors. Unit 29 confirms reservation and receipt paths do not verify a shared manifest identity. | **T1 BLOCKED** on complete field, encoding/version, ordering, name/duplicate/empty and legacy rules. **T2/T6 BLOCKED** on stable manifest identity and explicit binding/compatibility policy. T3/T4 changed-request comparisons also depend on D-01. |
| **D-INT-02 attempt/redelivery/correction** | Unit 29 confirms caller-supplied IDs/fingerprint/bytes; lower-level new-attempt gate is a terminal predecessor plus unauthenticated literal-True flag; coordinator wrapper omits that flag. Transport retry preserves the existing attempt. Receiver dedupe is EffectId+fingerprint, not attempt. No correction parent exists. | **T2 BLOCKED** on D-01 manifest identity plus D-02 identity allocation, command/effect scope, authorization and reservation authority. **T3 BLOCKED** on exact redelivery versus explicit rerun and same-byte rerun rule. **T4 BLOCKED** on correction parent/cardinality and prior-evidence preservation. **T6 BLOCKED** on the reservation as authoritative manifest source. |
| **D-INT-03 current/history** | Unit 27 confirms only a private in-memory active-attempt selector per effect and per-attempt stale/fence rejection; no owner-defined cross-attempt current/history policy. | **T5 BLOCKED** on currentness, failure/cancel/concurrency and replay/rebuild rules. Cross-attempt/currentness part of **T9 BLOCKED** on D-03. Existing stale-attempt/fence assertions remain valid and are not substitutes for T5. |
| **D-INT-04 report/publication** | Unit 25 confirms immutable receipt revision and destination/key publication replay, but no exact rendered report bytes/format/length/digest or recipient acknowledgement. Unit 24 captures formatter structure/escaping/bounds but not exact bytes. | **T7 BLOCKED** on receipt projection, serialization, byte bounds, payload digest and publication-key scope/outcome semantics. **T8:** read-only source baseline is distinct from normative golden assertions; exact bytes and owner-approved compatibility target are still missing, so golden assertions remain BLOCKED. |
| **D-INT-05 artifact provenance/release** | Unit 26 confirms strong in-memory integrity/membership/quarantine/release checks but no authenticated ExecutionId/producer-to-bytes provenance or independent durable read-back; release-grant model authorization replay parity remains unresolved. | Preserve existing T9 integrity/release tests. Provenance-specific T9 extension **BLOCKED** on D-05 trust boundary and measurement/read-back/release decisions. Adapter/host proof remains separate. |

The register and traceability dependency order is coherent: D-01/T1 precedes manifest-dependent T2/T6; D-02/T2 precedes T3/T4 and T6; D-03 precedes T5 and cross-attempt T9; D-04 precedes T7 while T8's read-only capture is separable; D-05 precedes provenance-only T9. T2 depends on both D-01 and D-02, not D-02 in isolation.

## 3. Receipt-to-reservation/manifest seam: exact source finding

`build_request_manifest` returns a digest-only object; source/input bytes are not retained. `FakeOutboxStore.reserve` accepts caller-supplied request fingerprint and request bytes, but no manifest object/version/digest and does not recompute the fingerprint from those bytes. `FakeCoordinator.reserve` forwards only those values and records the fingerprint in its journal event.

`ResultReceiptStore.create_receipt` accepts optional `request_manifest_sha256`. When supplied, it checks only lowercase SHA-256 syntax and includes the value in the receipt fingerprint; when omitted, it preserves the legacy canonical receipt shape. It does not retrieve a reservation, compare the digest to a reserved manifest, or require the digest for a given effect/attempt. Artifact entries are checked against the receipt's effect and attempt, which is a separate association.

The composed `FakeCoordinator.create_result_receipt` signature does not accept `request_manifest_sha256` and does not forward one to the receipt store. Thus the direct receipt-store optional field is not an end-to-end coordinator capability. There is no shared reservation/manifest/receipt source-of-truth binding in this path. This is a source fact, not a decision that the field must become mandatory; legacy omission must remain compatible until owner policy and separate authorization say otherwise.

## 4. Owner response packet completeness: factual delta missing

The packet captures the broad D-01/D-02 choices, same-attempt transport reconciliation, same-attempt receipt predecessor rule, and optional receipt digest. However, its source-verifiable facts do **not** explicitly capture three newly verified composition details:

1. **Coordinator new-attempt seam:** `FakeOutboxStore.reserve` has `new_attempt_authorized`; `FakeCoordinator.reserve` has no corresponding parameter and calls the store without it. The lower-level boolean is only a model input, not authenticated user authorization.
2. **Receiver idempotency key:** `FakeOutboxStore.consume` stores one consumer receipt under `effect_id` alone; its API has no attempt argument. Same fingerprint is duplicate; changed fingerprint is conflict. It therefore models EffectId+fingerprint semantics, not per-attempt dedupe.
3. **Composed receipt manifest seam:** `FakeCoordinator.create_result_receipt` neither accepts nor forwards the optional manifest digest. A direct `ResultReceiptStore` call can attach a syntactically valid digest, but no code compares it to the outbox reservation.

These belong as additional source-verifiable facts in a future owner-packet revision, not as inferred owner choices. They sharpen the questions about effect scope/idempotency and the authoritative reservation/receipt binding. No owner packet edit is made in this unit.

## 5. T9 duplicate-coverage guard

No new generic T9 integrity matrix is justified by this audit. Existing tests already exercise artifact digest/length and exact replay, immutable artifact identity, partial-write and digest-mismatch quarantine, receipt effect/attempt membership, artifact membership in receipt, latest-receipt release gating, exact object version, authorization scope/freshness, and transfer byte-count/digest completion. The traceability matrix correctly says to preserve this coverage.

Keep three distinct possible scopes separate:
- **Existing integrity/release coverage:** retain; do not duplicate.
- **Cross-attempt/currentness association:** blocked on D-03; only add a concrete missing case after that rule is decided.
- **Trusted producer provenance/read-back:** blocked on D-05; a digest or caller metadata cannot prove which execution produced bytes.

The release-grant authorization-before-idempotency parity finding from Unit 26 is a model-contract discrepancy to preserve in the audit trail; it does not by itself justify duplicating T9 artifact integrity tests or selecting replay/revocation policy.

## 6. Exact answer fields needed before future test design

- **T2:** D-01 complete manifest field/version/serialization/legacy rules; D-02 command-to-effect cardinality and scope; identity allocator/authority for CommandId, EffectId and DispatchAttemptId; explicit authorization record/source and commit point; authoritative reservation fields and exact immutable request; whether/how reservation binds manifest version+digest.
- **T3:** exact lost-ack redelivery identity and request bytes/token; user action that authorizes a new execution; whether identical-byte rerun is always a distinct attempt; changed-manifest behavior and terminal predecessor requirements.
- **T4:** whether correction is same command/effect or new command/effect; immutable parent identity (including same-byte rerun); authorization provenance; preservation/queryability of prior attempts, receipts and artifacts; prohibition on cross-attempt receipt predecessor.
- **T6:** whether digest is required for all new receipts or only versioned receipts; exact comparison to the authoritative reservation for the same effect/attempt; behavior for missing/mismatched/legacy digest; migration/compatibility rule and coordinator composition boundary.

A high-level A/B/C choice alone is insufficient. A partial answer leaves dependent tests BLOCKED. Even complete semantic answers do not authorize schema/code/test changes or execution; obtain separate approval.

## 7. Disposition

D-INT-01..05 remain OPEN. T1–T7 remain BLOCKED on their recorded prerequisites; T8 golden assertions remain BLOCKED; T9 existing coverage is preserved and provenance/cross-attempt extensions remain blocked. No owner decision or authorization inferred. No code, tests, workflows, schemas, canonical IDs, PRs, or architectural choices changed. Tests/CI/device/host execution **NOT RUN**. Issue #1 remains OPEN; C0 remains BLOCKED / INCOMPLETE. Preserve LOOP-01..14, CASE-01..16, D-IDs, OD-01..13, Pyodios artifact/no-rerun and owner-controlled PR #2/#3/#4.
