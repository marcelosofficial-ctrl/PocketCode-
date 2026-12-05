# Issue #1 — T9 source/test overlap and provenance gap audit

**Unit:** 50 — source-only audit, 2026-12-05  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Baseline HEAD:** `4a2531e0f1107c3e2ba08b31ed8305809b8ae4cd`  
**Status:** NOT IMPLEMENTED / NOT RUN. No code, tests, CI, device, host, workflow, issue or PR changes.

## Finding

T9 already has substantial but deliberately fragmented model coverage. Retain the existing tests; duplicate digest, length, membership, quarantine, object-version, release-intent, worker-fence or transfer-lifecycle assertions would not close the D-INT-05 gap. No inspected test binds an accepted journal producer's identity to the exact bytes staged as an artifact. Event and artifact records can share EffectId/AttemptId labels, but co-presence is not proof that the identified producer generated those bytes.

No additional narrow model assertion is justified before the owner defines D-INT-05's trust anchor, execution-to-attempt binding, byte-measurement point and read-back authority. Such a test now would silently choose the missing provenance policy.

## 1. Existing artifact and receipt coverage — retain

Source: `scripts/result_receipts.py`; tests: `scripts/test_result_receipts.py`.

- **Digest, length and immutable staging:** `test_stage_records_exact_digest_size_and_attempt`, `test_exact_artifact_replay_is_idempotent`, `test_artifact_identity_cannot_overwrite_different_bytes`. `stage_artifact` hashes supplied immutable bytes and records measured length and an in-memory object version.
- **Quarantine:** `test_partial_write_is_quarantined`, `test_digest_mismatch_is_quarantined`, `test_quarantined_artifact_cannot_be_released`.
- **Receipt membership/scope:** `test_receipt_binds_attempt_evidence_and_artifact_manifest`, `test_receipt_rejects_artifact_from_different_effect_with_same_attempt_id`, `test_receipt_rejects_mismatched_artifact_attempt`, `test_release_requires_artifact_membership_in_named_receipt`, `test_release_binds_exact_object_version_and_operation_scope`.
- **Revision/immutability:** `test_revision_key_cannot_be_reused_for_changed_content`, `test_later_observation_creates_new_linked_version`, `test_revision_predecessor_must_match_effect_and_attempt`, `test_receipt_versions_must_extend_latest_without_forking`, `test_historical_receipt_cannot_authorize_new_release_after_successor`, `test_latest_receipt_removing_artifact_denies_release_without_reviving_history`.
- **Release/transfer:** `test_release_rechecks_authorization_on_each_request`, `test_stale_attempt_cannot_release_artifact`, `test_expired_or_revoked_authorization_is_denied`, `test_release_grant_reservation_returns_no_artifact_bytes`, `test_lost_reservation_response_recovers_same_grant_after_receipt_successor`, `test_new_release_request_cannot_reserve_superseded_receipt`, `test_interrupted_transfer_resumes_same_grant_and_monotonic_progress`, `test_release_transfer_progress_rejects_regression_and_overshoot`, `test_release_transfer_requires_full_length_and_matching_digest`, plus cancellation/completion guards.

These are in-memory assertions. A supplied `reported_sha256` is compared with the locally computed digest; it does not authenticate the writer. The in-memory object version is not durable versioning or independent read-back. `test_stale_attempt_cannot_release_artifact` checks a caller-supplied current-attempt mismatch for that release; it is not D-INT-03's cross-attempt current-selector/history contract.

## 2. Existing event identity coverage — separate path

Source: `scripts/event_journal.py`; tests: `scripts/test_event_journal.py`.

Relevant methods: `test_accepts_verified_authorized_producer`, `test_same_source_event_id_from_different_authenticated_producer_is_quarantined`, `test_same_source_event_id_cannot_be_replayed_across_attempt_scope`, `test_wrong_audience_rejected`, `test_unauthorized_source_rejected`, `test_unverified_object_rejected`, `test_quarantine_is_append_only_and_does_not_replace_accepted_event`, plus fence/snapshot tests.

`AuthenticatedProducer` is caller-created data. `_validate_producer` checks type, nonempty fields, audience and source allow-list; credential verification is delegated to a trusted adapter. The credential fingerprint is checked for non-emptiness but is not stored on `JournalEvent`. Events retain producer issuer/subject/key ID and payload bytes/digest. This proves model-level identity/replay behavior conditional on supplied data, not credential possession or process identity.

## 3. Receipt composition does not create provenance

`ArtifactInput` contains artifact ID/name/media type, EffectId, AttemptId, bytes, write-complete flag and optional reported digest; it has no ExecutionId, producer identity, credential/channel reference or trusted output-stream handle. `stage_artifact` measures received bytes. `create_receipt` checks artifact EffectId/AttemptId against the receipt and may capture a live journal snapshot. That snapshot supplies observation/accepted-event high-waters and attempt-scoped conflict sequence numbers, not an event-to-artifact digest relation or producer-to-byte attestation.

A receipt containing an artifact manifest and journal watermarks therefore does not prove the event producer created the artifact. No inspected `test_result_receipts.py` or `test_event_journal.py` method asserts that link.

## 4. Release-grant model — adjacent, not provenance

`scripts/release_grant_conformance.py` and `scripts/test_release_grant_conformance.py` cover receipt-head CAS, exact release-intent authorization scope, idempotency, staged grant/event/outbox atomicity in the model, worker lease fencing, progress bounds, event digest/order and outbox delivery. `ReceiptHead` contains receipt revision, artifact ID, object version and length; the grant model has no `AuthenticatedProducer`, ExecutionId or producer-to-bytes attestation. These tests do not substitute for provenance. Keep Unit 49's replay-order differences between the grant models; do not merge their guarantees.

## 5. T9 disposition and gates

| Evidence slice | Disposition |
|---|---|
| Digest/length, immutable identity, partial-write and digest-mismatch quarantine | Existing model coverage retained |
| Receipt membership, EffectId/AttemptId matching, revision and object-version release checks | Existing model coverage retained |
| Release authorization snapshot, grant replay, worker fencing, progress and transfer digest/lifecycle | Existing model coverage retained; not real policy or durable adapter proof |
| Event producer identity, payload integrity, replay/conflict and fencing | Existing journal coverage retained; adapter authentication not proven |
| Producer identity bound to exact artifact bytes | Missing; D-INT-05 OPEN, provenance-specific T9 BLOCKED |
| Cross-attempt current selector/history | D-INT-03; not resolved by exact-attempt release guard |
| Durable object read-back, process/stream identity and external authorization freshness | Host/adapter proof; UNKNOWN / NOT RUN |

**No duplicate assertion or new model test is proposed.** Revisit only after the owner resolves D-INT-05 trust and measurement choices. Do not infer an owner option, schema, authorization/revocation policy or storage design.

Issue #1 OPEN; seven criteria unchecked; C0 BLOCKED / INCOMPLETE. D-INT-01..05 OPEN. T9 integrity/association coverage retained; provenance D-INT-05-gated; cross-attempt currentness D-INT-03-gated. Tests/CI/device/host NOT RUN. PRs #2/#3/#4 untouched. Preserve LOOP-01..14, CASE-01..16, D-IDs, OD-01..13 and the Pyodios no-rerun rule.
