# Issue #1 — provider-neutral task/attempt/receipt interoperability contract

**Date:** 2026-12-04  
**Status:** Conceptual contract proposal; NOT IMPLEMENTED / NOT RUN.  
**Authority:** Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13. No schema freeze, implementation, migration or host/provider/runtime/storage/transport selection is authorized.

## 1. Purpose and boundary

Define portable identity/evidence relationships across explicit user input, intended effect, dispatch attempt, execution boundary, accepted observations, immutable receipts, output artifacts and user-initiated AI handoff. PocketCode owns these control-plane relationships; a runner/provider task ID is only an external correlation reference.

This is a conceptual interoperability layer, not a production architecture. The branch has pure/in-memory models, not an executable PocketCode host, authenticated ingress or durable coordinator. Digests identify bytes relative to a digest; they do not authenticate producers, prove execution correctness, containment or release authorization.

## 2. Entity and identity vocabulary

Keep identities distinct and opaque outside their owning boundary:

| Identity | Meaning / invariant |
|---|---|
| **CommandId** | Accepted logical user command; not a provider job or execution. |
| **EffectId** | One intended externally observable effect; stable while reconciling that same effect. |
| **RequestManifest** | Versioned immutable description/digests of exact semantic inputs; not a dispatch. |
| **DispatchAttemptId** | One authorized execution attempt. Transport redelivery reuses it; a genuinely new execution gets a new one, even with identical bytes. |
| **ExecutionId** | Actual execution instance assigned by the boundary, when known; not interchangeable with provider task ID. |
| **ObservationSequence** | Coordinator-assigned accepted evidence order; producer timestamps do not replace it. |
| **ResultReceiptId + revision** | Immutable evidence projection for one effect/attempt; successor preserves predecessor/reason. |
| **ArtifactId + object version** | Immutable output object/version with exact bytes, digest and producing attempt; filename is not identity. |
| **PublicationAttemptId** | One user-initiated report copy/share; not execution or artifact identity. |
| **External reference** | Namespaced provider task, worker, process or clipboard reference; correlation only. |

Correction lineage belongs at command/effect/attempt level: changed semantic request gets a new DispatchAttemptId linked to its prior attempt. Do not overload ResultReceipt.predecessor_receipt_id for cross-attempt correction: the current model requires a receipt successor to belong to the same effect and attempt. Receipt revisions and corrected attempts are different relationships.

## 3. Semantic request manifest

Create a canonical, immutable, versioned manifest from explicitly selected source/inputs before dispatch. It should bind:
- schema version and canonicalization algorithm;
- source byte length and SHA-256;
- ordered input entries: safe logical name, byte length and SHA-256, plus digest of the canonical ordered input manifest;
- entrypoint identity;
- runtime identity/version and effective resource/policy revision when selected by an authorized host;
- semantic request fingerprint over applicable fields, with explicit unavailable markers where allowed.

Do not place source/input contents in public reports by default. A digest alone cannot rerun work; exact-input retention/recovery needs a separately approved policy. Define byte encoding, path/name rules, ordering and duplicate-name behavior before freezing schema.

**Current mapping:** `scripts/request_manifest.py` provides frozen InputRecord/RequestManifest digest models for source and ordered inputs; bytes are not retained. It lacks schema version, entrypoint, runtime, policy/resource revision and command/effect/attempt identities. `ResultReceipt.request_manifest_sha256` optionally binds the digest; omission preserves legacy receipt fingerprints. These are partial model capabilities, not an end-to-end host contract.

## 4. Binding and lifecycle

1. **Accept:** validate explicitly selected source/inputs and safe names; create manifest and command/effect intent.
2. **Reserve:** durably bind CommandId, EffectId, manifest version/digest, policy revision, DispatchAttemptId, request fingerprint and dispatch intent before external dispatch.
3. **Dispatch:** submit the exact reserved request; record namespaced external reference/acknowledgement as observations.
4. **Observe:** authenticate producer/channel; authorize tenant/effect/attempt; validate policy/fence; deduplicate source event identity; append immutable raw evidence and assign accepted sequence.
5. **Project:** derive execution verdict, overall job/evidence disposition and artifact disposition separately. Preserve lifecycle, child/wrapper/interpreter facts, collection, cleanup and uncertainty.
6. **Receipt:** snapshot accepted evidence high-water, manifest digest, projection, collection/cleanup, evidence references/digests, uncertainty and exact artifact manifest into immutable revision.
7. **Publish:** render bounded report from resolved receipt; bind format version, UTF-8 byte length and SHA-256 to receipt revision; record a separate PublicationAttemptId and observed copy/fallback result.
8. **Correct:** require explicit approval; changed semantic input creates new manifest/attempt linked to predecessor. Preserve prior evidence/output.
9. **Recover:** reconstruct from durable intent/events/receipts; reconcile the same attempt before retry. Lost acknowledgement, report copy or UI update is not a reason to rerun.

## 5. Retry, idempotency and ordering

- **Transport retry:** reuse EffectId, DispatchAttemptId, manifest fingerprint, exact serialized request and provider idempotency metadata. Reconcile original resource; UNKNOWN stays UNKNOWN if lookup is non-authoritative.
- **New execution:** an explicit user rerun is a new attempt even if manifest bytes are identical. This differs from redelivery of an already-reserved attempt.
- **Changed request:** source/input/order, entrypoint, runtime, resource limit or effective policy changes the semantic fingerprint and requires a new attempt; never reuse the old key for changed content.
- **Out-of-order completion:** each observation/receipt/artifact stays bound to its own attempt/manifest. A late A result cannot update displayed B. Use accepted sequence, not client wall clock.
- **Ambiguous acknowledgement:** mark RECONCILING/UNKNOWN. Absence from delayed/expired lookup does not prove no execution.
- **Receipt revision:** changed accepted evidence creates a successor for the same attempt; same key/content is idempotent, changed content conflicts. Never rewrite historical receipt bytes.
- **Copy retry:** reuse same receipt revision, report schema and exact digest. Changed payload is not replay under same publication key. Never rerun execution to retry publication.

## 6. Evidence authority and uncertainty

Retain raw observation, producer identity/class, authenticated source, tenant/effect/attempt/execution binding, source event ID, accepted sequence, source occurrence time, coordinator observation time and payload digest. Timestamps are metadata, not event order.

Only authenticated coordinator may author lifecycle transitions. Direct-child natural exit requires trusted wait/status evidence for exact execution/attempt. Wrapper exit, signal termination, embedded Python exception/SystemExit, worker self-report and provider task state are distinct facts. A typed producer string or digest is not authentication.

Use VERIFIED, OWNER-REPORTED, DOCUMENTED, INFERRED, UNKNOWN, NOT RUN, NOT AUTHORIZED, BLOCKED and INCOMPLETE precisely. Missing, stale, unauthenticated, mismatched or contradictory evidence stays explicit; never coerce it into PASS/FAIL. Execution PASS does not prove collection, cleanup, policy compliance, release or recipient receipt.

## 7. Artifact and publication contracts

Artifact lifecycle is separate from execution: staged → write-complete → read-back integrity verified or quarantined → receipt-bound → freshly authorized → release reserved/transferring/completed/cancelled. Partial writes, digest mismatches, stale receipt versions, unknown required cleanup or missing authorization block release as required by OD-02..OD-08. Bind ArtifactId, immutable object version, safe name, media type, byte length, SHA-256 and producing attempt; revalidate bytes and current authorization at release.

Publication is separate: report prepared → clipboard write requested → host-reported success/failure. Selectable-text fallback is separately observable. Recipient acknowledgement exists only when a receiver returns evidence bound to exact report digest. Clipboard success does not prove paste, delivery, reading or AI consumption. Copy retry republishes; it never executes again.

**Current mapping:** `ResultReceiptStore` stages immutable artifact bytes/digests, binds entries to effect/attempt and creates in-memory receipt revisions with evidence and optional manifest digest. `PublicationAttempt` has receipt, destination, attempt number, disposition, timestamp and optional idempotency key, but no explicit PublicationAttemptId, report format, exact report digest/length or recipient acknowledgement. `publish_report()` records caller-supplied success. The formatter accepts caller mappings, not an authenticated receipt projection. These documented gaps are not solved by this proposal.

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

No LOOP/CASE/OD meaning or report format 1 changes. Keep future report-format-2 migration separately gated; do not silently reinterpret legacy reports.

## 9. Source pins and disposition

Active-branch sources reviewed:
- `scripts/request_manifest.py` `d4894137`; tests `e58becce`.
- `scripts/result_receipts.py` `fb35c47e`; manifest/receipt tests `e89733c2`.
- `scripts/execution_projection.py` `f32237c8`; `scripts/report_contract.py` `2459137b`.
- `ISSUE1_SEMANTIC_REQUEST_ATTEMPT_PROVENANCE_TRACE_20261204.md` `6ceb2bfc`; report-copy review `d35fb2e6`.
- Lifecycle/receipt contract `b0554e9e`; report-v2 migration plan `7728aed0`.

**Disposition:** conceptual contract consolidated; end-to-end interoperability remains NOT IMPLEMENTED / NOT RUN. No source/tests/workflows/canonical acceptance/PRs changed. No tests/CI, device action, installation, account, workload, deployment, spend or host/provider/runtime/storage/transport selection. Issue #1 remains OPEN; C0 BLOCKED / INCOMPLETE. Preserve Pyodios artifact/no-rerun, PR #2/#3/#4 and all LOOP/CASE/D/OD identifiers.
