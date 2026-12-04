# Issue #1 — D-INT-05 artifact provenance and release-evidence source audit

**Date:** 2026-12-04  
**Status:** Unit 26 source-only audit at pinned HEAD; owner decision remains OPEN; NOT IMPLEMENTED / NOT RUN.  
**Scope:** Trace artifact bytes, digest/length, object version, receipt membership, attempt association, quarantine, release-authorization snapshot and transfer grant through the in-memory implementation and focused tests. Identify only concrete gaps not already covered. No D-INT-05 decision, OD change, test/code change or live proof is authorized.

## 1. Pinned source set

Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Audited HEAD: `75eb20e0e7de2fd9022a359a83b15140ce814e6d`

| Source | Blob SHA | Surface inspected |
|---|---|---|
| `scripts/result_receipts.py` | `fb35c47e5b423f2b56b6631095b24a595b0a8a18` | artifact staging, receipt manifest, release predicate, grant reservation/replay, progress/completion |
| `scripts/test_result_receipts.py` | `5ddf77b52c3e8419c13e99210a327e0a87d3405e` | artifact, receipt association, quarantine, authorization, object-version and grant lifecycle tests |
| `scripts/release_grant_conformance.py` | `8d41c2052570383eb9388a81fd8d16e38d43dc62` | receipt-head CAS, stable intent fingerprint, authorization binding, atomic-intent model, worker fencing |
| `scripts/test_release_grant_conformance.py` | `3764e975b2bee7a0d16e777f9f7fdbf9106015da` | CAS/replay, stale head, crash, worker fencing, progress, event and outbox tests |
| `AI_COLLAB/BROWSER_ARTIFACT_STORAGE_RECOVERY_CONTRACT_20261112.md` | `7608c8115f0fe2005eb96e72f247fda7977a7818` | proposed read-back, manifest, receipt-head digest and recovery boundary |
| `AI_COLLAB/RELEASE_GRANT_CONCURRENCY_AND_CRASH_CONTRACT_20261107.md` | pinned at this HEAD | proposed durable grant/head/outbox/fencing and adapter proof boundary |
| `AI_COLLAB/ISSUE1_INTEROPERABILITY_CONTRACT_DECISION_REGISTER_20261204.md` | `65620b6897ff4bbb1cd7b88c9640924dfa24f432` | D-INT-05 owner decision and safe default |

No tests, CI, device or host actions were run.

## 2. Existing artifact and receipt guarantees

`ArtifactInput` supplies an artifact ID, logical name, media type, EffectId, attempt ID, bytes, a caller-provided `write_complete` flag and an optional reported SHA-256. `stage_artifact()` requires immutable `bytes`, validates the safe basename and literal boolean, computes SHA-256 and byte length, and quarantines incomplete writes or a supplied digest mismatch. It stores the entry and a bytes copy in an in-memory dictionary. The object version is generated as `{artifact_id}:v1`; a different payload cannot overwrite an existing artifact ID.

`create_receipt()` resolves every artifact ID from that store, rejects unknown artifacts and effect/attempt mismatches, and embeds the complete immutable manifest entry (including object version, length, digest, integrity state and quarantine flag) in the receipt fingerprint. Receipt revisions are immutable, same-effect/same-attempt predecessor chains; the release path selects the latest receipt for that exact pair.

Focused tests already cover:
- computed digest, exact byte length, attempt association, exact replay and changed-byte overwrite rejection;
- partial-write and digest-mismatch quarantine;
- artifact-to-receipt binding and rejection of cross-effect/cross-attempt membership;
- exact receipt membership, latest-revision gating, historical-revision denial, artifact removal and object-version rollover;
- fresh authorization checks for allowed/denied, stale attempt, scope, expiry and revocation;
- quarantined artifact denial and integrity recheck before returning bytes.

These are meaningful **in-memory model** guarantees. Do not duplicate them as new T9 tests.

## 3. Existing release-grant guarantees

The `ResultReceiptStore` grant path returns no artifact bytes at reservation. It records receipt/effect/attempt/artifact/object-version identity, principal/tenant/scope, original authorization ID and policy revision. Request identity is namespaced by principal, tenant and request key; the stable fingerprint binds the requested receipt/artifact/operation and authorization identity fields. Exact replay returns the existing grant; changed intent conflicts. Tests cover no-byte reservation, lost-response replay after a receipt successor, stale receipt denial for a new key, refreshed authorization replay, changed scope conflict and namespace isolation.

Transfer tests cover reserved → transferring → progress → completed/cancelled, monotonic bounded byte counts, full-length completion, digest equality against the stored artifact, stable completion replay, and no retroactive cancellation after completion. Grant events are appended in the in-memory model.

The separate `ReleaseGrantContractModel` adds a receipt-head compare-and-swap model, revision/object-version pinning, principal/tenant request-key namespace, authorization-to-intent binding, crash-before-commit simulations, aggregate/event/outbox atomic visibility, worker leases/fencing, monotonic bounded progress, event digest/order/deduplication and idempotent outbox marking. Its tests establish those reference-model transitions only—not database transactions, concurrency or restart recovery.

## 4. Concrete gaps and contract mismatches

1. **No trusted producer-to-bytes provenance.** `ArtifactInput` contains caller-supplied bytes and EffectId/attempt ID, but no ExecutionId, authenticated producer identity, execution-session binding, trusted output manifest or authenticated stream/source reference. The model hashes the supplied bytes; that does not establish which process produced them. This is the central D-INT-05 decision, not a defect that can be fixed by another digest test.

2. **No independent storage read-back.** `stage_artifact()` computes the digest from the input buffer and stores an in-memory copy. It has no storage API, read-back observation, independently measured stored length/digest, or storage transaction. The optional reported digest can detect disagreement with the input buffer, but is not evidence that a separately persisted object was read back. The Browser Artifact Storage Recovery Contract already specifies stage → read-back → manifest commit; this source model does not implement that protocol.

3. **Object version and receipt-head binding are narrower than the storage contract proposal.** The artifact version is a deterministic in-memory label, not a backend-issued immutable object version. `ResultReceiptStore.ReleaseGrant` pins receipt ID and object version but does not snapshot receipt revision/hash or artifact digest/length in the grant. The separate CAS model pins receipt revision, artifact ID, object version and length, but its `ReceiptHead` and stable-intent fingerprint have no receipt digest or artifact digest. The browser storage contract calls for a full receipt-head tuple including canonical receipt digest and exact artifact digest/length. This is a documented model-to-proposal delta; whether to add a provenance link or alter the grant contract remains owner-controlled under D-INT-05 and storage selection.

4. **Authorization replay semantics differ between the two models.** `ResultReceiptStore.reserve_release()` validates authorization field types and principal/tenant, then checks the idempotency index before calling `release_artifact()`. An existing-key replay therefore returns the prior grant without re-evaluating `authorized`, `revoked`, `observed_at_ms` or `expires_at_ms`. By contrast, `ReleaseGrantContractModel.reserve()` requires `auth_allowed is True` and exact principal/tenant binding before its idempotency lookup; its test explicitly rejects an unauthenticated replay. In the first model, `start_release_transfer()` accepts only a grant ID and performs no fresh authorization check. The returned replay grant contains no bytes, and the grant-concurrency contract says replay is not itself permission to resume; however, the two models do not encode the same pre-lookup authorization rule. Revocation/resume after grant commit is explicitly unresolved. Record this as a parity and policy-boundary gap, not permission to choose revocation semantics.

5. **Transfer completion is not receiver proof.** The in-memory transfer path records caller-supplied progress and a caller-supplied observed digest, then compares the digest with the stored bytes. It does not observe a real transport sink, independently read the destination, bind a client acknowledgement or prove that a recipient received/retained the bytes. The concurrency contract correctly says a caller-reported digest is not client receipt; actual transport and client acknowledgement remain outside model coverage.

## 5. Existing coverage versus new assertions

| Area | Existing coverage | Disposition |
|---|---|---|
| Input digest/length and immutable artifact ID | `test_stage_records_exact_digest_size_and_attempt`, replay/overwrite tests | Preserve; no duplicate |
| Partial write / reported digest mismatch | quarantine tests and release denial | Preserve; no duplicate |
| Receipt membership / attempt / effect | receipt binding and mismatch tests | Preserve; no duplicate |
| Latest receipt / object version | superseded, removal and rollover tests | Preserve; no duplicate |
| Authorization fields and release predicate | allowed/denied, revoked/expired, scope, stale attempt, quarantine tests | Preserve; caller snapshot is not authenticated authority |
| Grant identity / request replay | lost response, refreshed auth, changed intent, tenant/principal scope tests | Preserve; reconcile the pre-lookup authorization discrepancy only after D-05 decision |
| Transfer progress / completion | bounded monotonic progress, full length and digest, cancellation/completion tests | Preserve; not a transport or recipient test |
| Durable head / event / outbox / fencing | deterministic reference-model tests | Adapter-only proof remains NOT RUN |

No additional T9 model assertion is justified until the owner chooses the trusted producer evidence boundary and decides whether the receipt-head digest/artifact-digest delta is normative. A future focused test may then assert the approved execution-to-artifact binding or authorization replay rule; it must not invent the schema or revocation policy.

## 6. Disposition and evidence boundary

**VERIFIED (source):** staged input bytes are hashed and length-counted; partial/mismatched inputs are quarantined; receipts bind immutable artifact manifest entries to effect/attempt; release checks current receipt membership, object version, quarantine, digest/length and caller-supplied authorization fields; grants pin release intent and model bounded transfer progress/completion.

**DOCUMENTED GAPS:** no authenticated ExecutionId/producer-to-bytes provenance; no independent stored-object read-back; proposed full receipt-head digest/artifact-digest tuple is not represented in either grant model; authorization replay semantics differ between the two models.

**UNKNOWN / NOT RUN:** actual producer identity, object-store durability and read-back, transaction isolation/CAS under concurrent processes, crash/restart recovery, trusted policy authentication/revocation, real stream byte delivery, transport enforcement and client acknowledgement.

D-INT-05 remains OPEN. T9's existing integrity/association coverage is preserved; provenance-specific T9 and adapter/host acceptance remain BLOCKED. Issue #1 remains OPEN; C0 BLOCKED / INCOMPLETE. No code, tests, workflows, canonical IDs, OD-01..13, release semantics, PRs, runtime/storage/host/provider/transport choices changed. Preserve the Pyodios artifact/no-rerun rule and owner-controlled PRs #2/#3/#4.
