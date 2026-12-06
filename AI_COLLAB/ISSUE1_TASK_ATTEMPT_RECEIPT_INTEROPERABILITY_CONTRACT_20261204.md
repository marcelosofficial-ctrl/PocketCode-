# Issue #1 — provider-neutral task/attempt/receipt interoperability contract

**Date:** 2026-12-04  
**Status:** Conceptual contract proposal; NOT IMPLEMENTED / NOT RUN.  
**Authority:** Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13. No schema freeze, implementation, migration or host/provider/runtime/storage/transport selection is authorized.

## 1. Purpose and boundary

Define portable identity/evidence across explicit input, effect, attempt, execution, observations, receipts, artifacts and user-initiated AI handoff. PocketCode owns these control-plane relationships; a runner/provider task ID is only an external correlation reference.

Conceptual only; not production architecture. The branch has pure/in-memory models, not an executable PocketCode host, authenticated ingress or durable coordinator. Digests identify bytes relative to a digest; they do not authenticate producers, prove execution correctness, containment or release authorization.

## 2. Entity and identity vocabulary

Keep identities distinct and opaque outside their owning boundary:

| Identity | Meaning / invariant |
|---|---|
| **CommandId** | Accepted logical user command; not a provider job or execution. |
| **EffectId** | One intended externally observable effect; stable while reconciling that same effect. |
| **RequestManifest** | Versioned immutable description/digests of exact semantic inputs; not a dispatch. |
| **DispatchAttemptId** | Proposed identity for one authorized execution attempt. Redelivery reuses it; a genuinely new execution gets a new one, even with identical bytes (D-INT-02 remains OPEN). |
| **ExecutionId** | Actual execution instance assigned by the boundary, when known; not interchangeable with provider task ID. |
| **ObservationSequence** | Coordinator-assigned accepted evidence order; producer timestamps do not replace it. |
| **ResultReceiptId + revision** | Immutable evidence projection for one effect/attempt; successor preserves predecessor/reason. |
| **ArtifactId + object version** | Immutable output object/version with exact bytes, digest and producing attempt; filename is not identity. |
| **PublicationAttemptId** | One user-initiated report copy/share; not execution or artifact identity. |
| **External reference** | Namespaced provider task, worker, process or clipboard reference; correlation only. |

Correction lineage (D-INT-02) belongs at command/effect/attempt level: a changed semantic request is proposed to get a new DispatchAttemptId linked to its prior attempt; authority and linkage remain owner decisions. Do not overload ResultReceipt.predecessor_receipt_id for cross-attempt correction: the current model requires a receipt successor to belong to the same effect and attempt. Receipt revisions and corrected attempts are different relationships.

## 3. Semantic request manifest

Create a canonical, immutable, versioned manifest from explicitly selected source/inputs before dispatch. It should bind:
- schema version and canonicalization algorithm;
- source byte length and SHA-256;
- ordered input entries: safe logical name, byte length and SHA-256, plus digest of the canonical ordered input manifest;
- entrypoint identity;
- runtime identity/version and effective resource/policy revision when selected by an authorized host;
- semantic request fingerprint over applicable fields, with explicit unavailable markers where allowed.

Do not place source/input contents in public reports by default. A digest alone cannot rerun work; exact-input retention/recovery needs a separately approved policy. Define byte encoding, path/name rules, ordering and duplicate-name behavior before freezing schema.

**Current mapping:** `request_manifest.py` hashes source and ordered inputs; bytes are not retained. Schema version, entrypoint, runtime, policy and command/effect/attempt identity are absent. Receipt digest binding is optional for legacy compatibility; this is not end-to-end host proof.

## 4. Binding and lifecycle

1. **Accept:** validate explicitly selected source/inputs and safe names; create manifest and command/effect intent.
2. **Reserve:** durably bind CommandId, EffectId, manifest version/digest, policy revision, DispatchAttemptId, request fingerprint and dispatch intent before external dispatch.
3. **Dispatch:** submit the exact reserved request; record namespaced external reference/acknowledgement as observations.
4. **Observe:** authenticate producer/channel; authorize tenant/effect/attempt; validate policy/fence; deduplicate source event identity; append immutable raw evidence and assign accepted sequence.
5. **Project:** derive execution verdict, overall job/evidence disposition and artifact disposition separately. Preserve lifecycle, child/wrapper/interpreter facts, collection, cleanup and uncertainty.
6. **Receipt:** snapshot accepted evidence high-water, manifest digest, projection, collection/cleanup, evidence references/digests, uncertainty and exact artifact manifest into immutable revision.
7. **Publish (D-INT-04 gate):** proposed bounded receipt-derived report and separate PublicationAttemptId; exact-byte identity, format, serialization, key scope and outcomes remain owner-undecided.
8. **Correct (D-INT-02 gate):** proposed explicit approval and new-attempt lineage for changed input; owner has not selected the authority or predecessor model. Preserve prior evidence/output.
9. **Recover:** reconstruct from durable intent/events/receipts; reconcile the same attempt before retry. Lost acknowledgement, report copy or UI update is not a reason to rerun.

## 5. Retry, idempotency and ordering

- **Transport retry:** reuse EffectId, DispatchAttemptId, manifest fingerprint, exact serialized request and provider idempotency metadata. Reconcile original resource; UNKNOWN stays UNKNOWN if lookup is non-authoritative.
- **New execution (D-INT-02 gate):** distinguish an explicitly authorized rerun from redelivery; whether and how it allocates a new attempt remains an owner decision.
- **Changed request (D-INT-01/02 gates):** define semantic fields and fingerprint before deciding when changed content requires a new attempt; never replay changed content under an old key.
- **Out-of-order completion (D-INT-03 gate):** retain each observation/receipt/artifact's attempt binding. Desired T5 isolation is that late A cannot replace current B; cross-attempt currentness, display selection and ordering policy remain UNKNOWN pending owner decision.
- **Ambiguous acknowledgement:** mark RECONCILING/UNKNOWN. Absence from delayed/expired lookup does not prove no execution.
- **Receipt revision:** changed accepted evidence creates a successor for the same attempt; same key/content is idempotent, changed content conflicts. Never rewrite historical receipt bytes.
- **Copy retry (D-INT-04 gate):** proposed retry republishes the same selected receipt/report, never execution; exact-payload and key-replay rules remain owner-undecided.

## 6. Evidence authority and uncertainty

Retain raw observation, producer identity/class, authenticated source, tenant/effect/attempt/execution binding, source event ID, accepted sequence, source occurrence time, coordinator observation time and payload digest. Timestamps are metadata, not event order.

Only authenticated coordinator may author lifecycle transitions. Direct-child natural exit requires trusted wait/status evidence for exact execution/attempt. Wrapper exit, signal termination, embedded Python exception/SystemExit, worker self-report and provider task state are distinct facts. A typed producer string or digest is not authentication.

Use VERIFIED, OWNER-REPORTED, DOCUMENTED, INFERRED, UNKNOWN, NOT RUN, NOT AUTHORIZED, BLOCKED and INCOMPLETE precisely. Contradictory or unauthenticated evidence stays explicit. Execution PASS does not prove cleanup, policy compliance, release or recipient receipt.

## 7. Artifact and publication contracts

Artifact lifecycle is separate from execution: staged → write-complete → read-back integrity verified or quarantined → receipt-bound → freshly authorized → release reserved/transferring/completed/cancelled. Partial writes, digest mismatches, stale receipt versions, unknown required cleanup or missing authorization block release as required by OD-02..OD-08. Bind ArtifactId, immutable object version, safe name, media type, byte length, SHA-256 and producing attempt; revalidate bytes and current authorization at release.

Publication is separate: report prepared → clipboard write requested → host-reported success/failure. Selectable-text fallback is separately observable. **If in scope**, recipient acknowledgement requires receiver evidence bound to the exact report digest; its scope remains an owner decision. Clipboard success does not prove paste, delivery, reading or AI consumption. Copy retry never executes again.

**Current mapping:** in-memory receipts bind artifact bytes/digests to effect/attempt; manifest digest is optional. Publication lacks explicit PublicationAttemptId, format and exact-byte binding; success is caller-supplied and formatting accepts mappings, not authenticated receipts. The two release models differ on replay authorization; neither proves live producer origin (D-INT-05).

## 8. Compatibility crosswalk

| Obligation | Contract contribution | Current status |
|---|---|---|
| LOOP-01 | Explicit source/input selection and manifest before dispatch | Model digest only; host NOT RUN |
| LOOP-07 | Exact attempt/manifest/receipt lineage and truthful bounded report | Format 1 helper; end-to-end NOT RUN |
| LOOP-08 | User-initiated copy and selectable fallback, separate from execution | Model assertion only; host copy NOT RUN |
| LOOP-09 | Preserve prior result; correction creates distinct attempt | Design only; product flow NOT RUN |
| LOOP-11 | No implicit private inputs/secrets in report | Host privacy canary NOT RUN |
| CASE-12 | Copy after failed/incomplete run without hiding uncertainty | Pure model only; host NOT RUN |
| CASE-13 | Lost dispatch acknowledgement reconciles same attempt | Design only; host/provider proof NOT RUN |
| CASE-16 | Reverse-order completions remain bound to own attempt | Host proof NOT RUN |
| CASE-04 / OD-09..13 | Lifecycle, termination, policy, cleanup, artifact and client evidence stay distinct | Model/contract only; acceptance INCOMPLETE / NOT RUN |

**T1–T9 disposition (design status, not execution):** T1 BLOCKED D-INT-01; T2 D-INT-01/02; T3/T4 D-INT-02; T5 D-INT-03; T6 D-INT-01/02 plus T2 (not D-INT-03); T7 D-INT-04; T8 historical source inventory recorded; exact rendered bytes NOT CAPTURED; golden acceptance BLOCKED D-INT-04; T9 existing integrity coverage retained, cross-attempt currentness D-INT-03 and producer provenance D-INT-05. T1–T7 are BLOCKED; T9 extensions remain gated. No LOOP/CASE/OD meaning or owner-approved format-1 contract change is made here; active formatter source does add the Request manifest line under that label. Format-2 migration remains separately gated.

## 9. Source pins and disposition

**Active-branch blob pins** (8-character Git blob-SHA prefixes, not commit IDs; paths verified in the branch tree):
- `scripts/request_manifest.py` `d4894137`; `scripts/test_request_manifest.py` `e58becce`.
- `scripts/result_receipts.py` `fb35c47e`; `scripts/test_request_manifest_receipt.py` `e89733c2`; `scripts/test_result_receipts.py` `5ddf77b5`.
- `scripts/execution_projection.py` `f32237c8`; `scripts/test_execution_projection.py` `cbd756cc`.
- `scripts/report_contract.py` `2459137b`; `scripts/test_report_contract.py` `85109f05`.
- `AI_COLLAB/ISSUE1_SEMANTIC_REQUEST_ATTEMPT_PROVENANCE_TRACE_20261204.md` `6ceb2bfc`; `AI_COLLAB/ISSUE1_REPORT_COPY_TRUTHFULNESS_REVIEW_20261204.md` `d35fb2e6`.
- `AI_COLLAB/LIFECYCLE_TERMINATION_RECEIPT_ACCEPTANCE_20261112.md` `b0554e9e`; `AI_COLLAB/REPORT_PROJECTION_V2_MIGRATION_AND_ACCEPTANCE_20261112.md` `7728aed0`.

**Disposition:** conceptual proposal only; interoperability NOT IMPLEMENTED / NOT RUN. No source, tests, workflow, acceptance or PR changed; no live action or stack selection. Issue #1 OPEN; C0 BLOCKED / INCOMPLETE. Preserve Pyodios/no-rerun, PR #2/#3/#4 and all LOOP/CASE/D/OD IDs.
