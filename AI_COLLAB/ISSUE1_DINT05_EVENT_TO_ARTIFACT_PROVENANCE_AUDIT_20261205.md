# Issue #1 — D-INT-05 event producer and artifact-byte provenance boundary audit

**Date:** 2026-12-05  
**Status:** Unit 48 source-only audit at exact branch HEAD; D-INT-05 remains OPEN; NOT IMPLEMENTED / NOT RUN.  
**Repository:** `marcelosofficial-ctrl/PocketCode-`  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Audited HEAD:** `db3fdd8ff6f8ec1dd85cb2755b66907023aca615`

## Executive finding

The event journal and artifact store model two separate evidence paths. The journal accepts a caller-supplied `AuthenticatedProducer` value under an explicit trusted-adapter assumption; artifact staging accepts caller-supplied bytes plus EffectId/AttemptId and computes a digest. Receipts can include both artifact manifest entries and journal-derived watermarks, but no inspected source/test binds the journal producer identity to the staged bytes or proves that those bytes came from the identified execution process.

This is a model/evidence boundary, not a discovered production authentication mechanism. The audited branch has no implemented PocketCode executable host/adapter; real producer authentication, execution-to-byte binding and independent storage read-back remain UNKNOWN / NOT RUN.

## 1. Event-journal identity boundary

Pinned source: `scripts/event_journal.py` blob `e64d18be`; tests: `scripts/test_event_journal.py` blob `d30d95e2`.

- The module docstring states that authentication is supplied by a trusted adapter and that the module does not verify keys, signatures, certificates, sessions or external credentials.
- `AuthenticatedProducer` is a frozen data value containing issuer, subject, key ID, credential fingerprint, audience and authorized sources. Its construction is not cryptographically sealed or verified by this module.
- `_validate_producer` requires an instance of that dataclass, nonempty identity/fingerprint/audience fields, exact expected audience and a tuple authorizing the event source. These are model input checks; they do not authenticate the caller or validate the fingerprint against a credential.
- `append` records issuer, subject and key ID in `JournalEvent`; the credential fingerprint is checked for non-emptiness but is not persisted in that event. Event payload bytes and their digest are stored, along with source/event ID, timestamps and optional effect/attempt/fence.
- Source-scoped duplicate/replay checks compare issuer/subject and effect/attempt/fence with payload identity. Conflict quarantine records attempted issuer/subject/key ID. This protects the model's event identity/replay rules given the supplied identity; it does not prove who supplied the value.

Relevant tests include `test_accepts_verified_authorized_producer`, `test_same_source_event_id_from_different_authenticated_producer_is_quarantined`, `test_same_source_event_id_cannot_be_replayed_across_attempt_scope`, `test_unverified_object_rejected`, `test_wrong_audience_rejected` and `test_unauthorized_source_rejected`. Tests instantiate the dataclass directly with fixture strings. They verify acceptance/rejection and identity/replay behavior under the model contract, not adapter authentication, credential possession or process identity.

## 2. Artifact-byte and receipt boundary

Pinned source: `scripts/result_receipts.py` blob `fb35c47e`; tests: `scripts/test_result_receipts.py` blob `5ddf77b5`.

- `ArtifactInput` carries artifact ID, safe logical name, media type, EffectId, AttemptId, content bytes, a caller-supplied write-complete flag and optional reported digest. It has no ExecutionId, producer identity, credential/channel reference or trusted output-stream handle.
- `stage_artifact` validates the typed input and immutable bytes, computes SHA-256 and length from those bytes, quarantines a declared partial write or reported-digest mismatch, assigns an in-memory `{artifact_id}:v1` object version and stores a bytes copy. The digest proves identity of the bytes measured in this method, not their origin.
- `create_receipt` checks each staged artifact's EffectId/AttemptId against the receipt and embeds its manifest entry. Evidence references/digests are caller-supplied pairs. An optional live `EventJournal` supplies a snapshot scoped by EffectId/AttemptId, but that snapshot contains observation/accepted-event high-waters and conflict sequence numbers—not a producer-to-artifact binding or an event-to-artifact digest relation.
- The journal event and artifact can therefore share effect/attempt labels without the model proving that the event producer generated those bytes. Receipt co-presence is association, not provenance.

Existing tests establish digest/length, immutable artifact identity, quarantine, receipt membership, effect/attempt matching, receipt revision, authorization snapshot checks, object-version gating and transfer digest checks. They do not connect a particular `JournalEvent` producer to `ArtifactInput.content`.

## 3. Release-grant model separation

Pinned source: `scripts/release_grant_conformance.py` blob `8d41c205`; tests: `scripts/test_release_grant_conformance.py` blob `3764e975`.

The separate grant conformance model covers receipt-head CAS, artifact/object-version/length intent, caller-supplied authorization identity, idempotency, worker fencing and transfer lifecycle. Its receipt-head and grant structures do not carry `AuthenticatedProducer`, ExecutionId or a producer-to-bytes attestation. Its tests (including `test_unauthenticated_replay_is_rejected_before_idempotency_lookup`) address release-intent authorization/replay, not execution-output provenance. Do not conflate release authorization with producer authentication.

The prior source audit also identified a material model-parity distinction: `ResultReceiptStore.reserve_release` returns an exact-key prior grant before calling the release predicate again, whereas `ReleaseGrantContractModel.reserve` validates `auth_allowed` and principal/tenant before idempotency lookup. The first model's `start_release_transfer` takes only a grant ID and does not refresh authorization. These are different in-memory replay rules, not proof of real authorization freshness or a settled revocation/resume policy. Preserve the distinction; do not select a policy in this audit.

## 4. Verified facts, gaps and owner boundary

| Area | Source-supported conclusion |
|---|---|
| Event producer | Model accepts an adapter-asserted identity value; cryptographic/credential verification is outside EventJournal. |
| Event evidence | Event payload bytes/digest and supplied producer issuer/subject/key ID are retained; credential fingerprint is only checked for non-empty input. |
| Artifact bytes | Store hashes supplied bytes and records length/object-version/effect/attempt; it has no producer or ExecutionId field. |
| Receipt composition | Artifact manifest and journal snapshot can coexist, but no shared provenance key/digest links producer event to artifact bytes. |
| Release grant | Binds release intent/receipt/artifact/object version and authorization fields; no producer-to-bytes attestation. |
| Host proof | No audited executable host/adapter establishes actual credential verification, process identity, stream binding or independent durable read-back. |

D-INT-05 must remain OPEN. The owner packet's A/B/C choices remain intact: trusted runner manifest, coordinator-observed authenticated stream, or other/defer. The owner must decide trust anchor, execution/attempt binding, who measures bytes and performs read-back, partial-write/quarantine/object-version semantics and fresh release authorization. No schema or test behavior is inferred here.

**T9 disposition:** retain existing integrity, receipt-membership, quarantine, object-version and release-grant coverage. Provenance-specific T9 remains BLOCKED until D-INT-05 defines the evidence boundary. Cross-attempt currentness remains D-INT-03. Real process binding, durable object read-back and external authorization/freshness remain separate host proof.

## 5. Preservation and non-actions

No code, tests, workflow, issue, PR, runtime, provider, host, storage or transport was changed. No tests, CI, device or host actions were run. D-INT-01..05 remain OPEN; Issue #1 remains OPEN with seven acceptance criteria unchecked; C0 remains BLOCKED / INCOMPLETE. PR #2/#3/#4 remain untouched. Preserve LOOP-01..14, CASE-01..16, D-IDs, OD-01..13 and the Pyodios no-rerun rule.
