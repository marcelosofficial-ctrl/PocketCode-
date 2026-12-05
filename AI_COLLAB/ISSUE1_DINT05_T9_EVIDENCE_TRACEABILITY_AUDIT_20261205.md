# Issue #1 — D-INT-05 T9 evidence traceability audit

**Unit:** 51 — matrix/owner-packet reconciliation, 2026-12-05  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Audited baseline HEAD:** `06497fcfdd5d70339c8f43e9834b1930d8d37571`  
**Status:** Source/document audit only; NOT IMPLEMENTED / NOT RUN.

## Finding

Unit 50's T9 source/test overlap was reconciled into the D-INT matrix and owner packet. The three test suites cover separate in-memory surfaces; their combined presence does not create producer-to-artifact provenance. No duplicate test is justified before D-INT-05 defines the trust boundary.

Exact-attempt release checks reject a supplied attempt mismatch, but do not define which attempt is current across attempts or how late completion/history is presented. That remains D-INT-03, not D-INT-05.

## 1. Active source pins

| Path | Blob SHA |
|---|---|
| `scripts/event_journal.py` | `e64d18be2821a595fa417c1d61a15e6d7674cb8b` |
| `scripts/test_event_journal.py` | `d30d95e2b9ea0e994f286903777f9bde17d07300` |
| `scripts/result_receipts.py` | `fb35c47e5b423f2b56b6631095b24a595b0a8a18` |
| `scripts/test_result_receipts.py` | `5ddf77b52c3e8419c13e99210a327e0a87d3405e` |
| `scripts/release_grant_conformance.py` | `8d41c2052570383eb9388a81fd8d16e38d43dc62` |
| `scripts/test_release_grant_conformance.py` | `3764e975b2bee7a0d16e777f9f7fdbf9106015da` |

## 2. Method-level evidence

**Artifact/receipt — `test_result_receipts.py`:** `test_stage_records_exact_digest_size_and_attempt`, `test_exact_artifact_replay_is_idempotent`, `test_artifact_identity_cannot_overwrite_different_bytes`; `test_partial_write_is_quarantined`, `test_digest_mismatch_is_quarantined`, `test_quarantined_artifact_cannot_be_released`; `test_receipt_binds_attempt_evidence_and_artifact_manifest`, `test_receipt_rejects_artifact_from_different_effect_with_same_attempt_id`, `test_receipt_rejects_mismatched_artifact_attempt`, `test_release_requires_artifact_membership_in_named_receipt`; revision/fork, historical receipt, object-version rollover and exact EffectId/AttemptId scope tests; authorization recheck, stale-attempt, expiry/revocation, grant replay and transfer digest/lifecycle tests.

These verify supplied byte digest/length, in-memory immutability, quarantine, receipt association and model release rules. They do not authenticate the writer or prove durable read-back. The current-attempt check compares supplied `current_attempt_id` with artifact attempt; it is not a cross-attempt current selector.

**Producer identity — `test_event_journal.py`:** `test_accepts_verified_authorized_producer`, `test_duplicate_same_source_event_and_same_payload_is_idempotent`, `test_same_source_event_id_from_different_authenticated_producer_is_quarantined`, `test_same_source_event_id_cannot_be_replayed_across_attempt_scope`, changed-payload quarantine, audience/source/unverified-object rejection, fence and snapshot-order tests.

These exercise identity/replay/fence behavior conditional on a caller-created `AuthenticatedProducer`. The module delegates credential verification to a trusted adapter; `_validate_producer` does not authenticate credentials, and its fingerprint is not persisted. Journal tests do not verify artifact bytes.

**Release-head/CAS/outbox — `test_release_grant_conformance.py`:** grant/successor pinning, stale-head denial, one-successor CAS, `test_unauthenticated_replay_is_rejected_before_idempotency_lookup`, worker takeover fencing, progress/event/outbox atomicity, canonical event digest and idempotent outbox delivery tests.

This separate reference model has no `AuthenticatedProducer`, ExecutionId or producer-to-bytes attestation. Preserve Unit 49's replay-order finding: ResultReceiptStore may return an exact-key grant before rechecking freshness; ReleaseGrantContractModel validates authorization before idempotency lookup. Neither proves real policy authentication.

## 3. Disposition

| Evidence | Status |
|---|---|
| Digest/length, immutable artifact identity, quarantine | Existing model coverage retained |
| Receipt membership, EffectId/AttemptId, revision and object-version checks | Existing model coverage retained |
| Event producer value, payload integrity, replay/conflict and fencing | Existing journal coverage; adapter authentication unproved |
| Release intent, CAS, worker fencing, progress/digest and outbox | Separate model coverage; no durable/host proof |
| Producer identity bound to exact staged artifact bytes | Missing; D-INT-05 OPEN, provenance-specific T9 BLOCKED |
| Cross-attempt currentness/history | D-INT-03 OPEN; separate T9 currentness gate |
| Process/stream identity, durable read-back and live policy freshness | Host/adapter proof; UNKNOWN / NOT RUN |

No test binds an accepted event producer identity to the exact bytes passed to `stage_artifact`. EffectId/AttemptId co-presence, receipt watermarks, computed hashes and caller-reported digests do not prove the missing relationship. No new assertion is proposed before owner specifies trust anchor, ExecutionId/DispatchAttemptId binding, byte-measurement authority and read-back boundary.

## 4. Cross-document changes and branch recovery

Updated the D-INT-05 matrix row with exact source/test groups and owner-packet facts 9–10; all A/B/C options and gates remain unchanged. D-INT-01..05 remain OPEN. T9 integrity/association coverage is retained; D-INT-05 gates provenance; D-INT-03 gates cross-attempt currentness.

Also inspected `06497fc`: it adds a format-1 `Request manifest` line and two report tests. This is outside T9; D-INT-04 matrix mapping needs a separate refresh. Its local test statement was not independently verified here.

No source/test/workflow/issue/PR changes or test/CI/device/host/live-release actions. Issue #1 OPEN; seven criteria unchecked; C0 BLOCKED / INCOMPLETE; PRs #2/#3/#4 untouched. Preserve LOOP-01..14, CASE-01..16, D-IDs, OD-01..13 and the Pyodios no-rerun rule.
