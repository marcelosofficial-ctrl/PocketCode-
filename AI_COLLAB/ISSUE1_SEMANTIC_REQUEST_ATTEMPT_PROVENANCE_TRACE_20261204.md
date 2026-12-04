# Issue #1 — semantic request and attempt-provenance trace

**Updated:** 2026-12-04  
**Status:** source-only traceability addendum; proposal, NOT IMPLEMENTED / NOT RUN.  
**Authority:** preserves PRODUCT/EXECUTION_LOOP_ACCEPTANCE.md, LOOP-01..14, CASE-01..16, D-IDs and OD-01..OD-13. It does not amend canonical acceptance or authorize implementation.

## Finding

The project already distinguishes a logical command, intended effect, dispatch attempt, execution instance, accepted observation order and immutable receipt. It also says that a changed source, input digest, entrypoint, runtime, resource limit or effective policy is a different semantic request; a transport retry of the same idempotent request retains its attempt identity, while a genuinely new execution receives a new DispatchAttemptId.

The unresolved traceability gap is narrower: the design states that relationship, but the current pure verdict projection and in-memory receipt shape do not carry a complete, inspectable semantic-request manifest from the submitted source/input through the corrected attempt and final report. An attempt ID alone can correlate observations, but cannot demonstrate which exact source and inputs that attempt was meant to execute.

## Source-pinned baseline

All paths and blob SHAs below were fetched from branch `pocketcode-ai-workflow-director-research-2026-10-28` on 2026-12-04.

| Source | Blob SHA | Relevant boundary |
|---|---|---|
| `PRODUCT/EXECUTION_LOOP_ACCEPTANCE.md` | `c6714c27db52b2962fe8d1c7e6a16829d46a8338` | LOOP-07 requires run ID/runtime/status/exit/duration/output evidence; LOOP-09 requires preserving the previous result and distinguishing each rerun; CASE-13 covers ambiguous retry; CASE-16 covers out-of-order completion |
| `AI_COLLAB/EXECUTION_EVIDENCE_AND_RECOVERY_CONTRACT_20261106.md` | `4b8dbc58e5059fea7d44a654cbf07a22b9b9ccfe` | Defines semantic request changes, idempotent transport retry, new attempt identity, immutable receipt and append-only observations |
| `AI_COLLAB/LIFECYCLE_TERMINATION_RECEIPT_ACCEPTANCE_20261112.md` | `b0554e9e3b5f505a9caab69bc099918960dc7147` | Receipt binds attempt/execution, observation high-water, evidence digests, artifact manifest and immutable revision |
| `scripts/execution_projection.py` | `f32237c8c5ee5d62b0416b3dd867515ce567c21b` | Pure projection validates observation attempt IDs and sequence values; it is not authenticated ingress |
| `scripts/result_receipts.py` | `47057cf13d9364097c9abf61c88262c67a5418d1` | Receipt binds EffectId/attempt, evidence refs/digests and artifact manifest; artifact binds exact bytes hash to effect/attempt |
| `scripts/test_execution_projection.py` | `cbd756cce1bc42a6aab0d5c48d8fac6f56cce7c1` | Covers stale attempt mismatch, source class, sequence validation and lifecycle contradictions |
| `scripts/report_contract.py` | `2459137b6f8d4b6bfadd6218e5a9bd92e75b0817` | Format 1 emits a Run ID and evidence fields, but is an untrusted-input formatter |
| `scripts/test_report_contract.py` | `85109f056009d65a274e9306deb39b68e1fefbd2` | Tests bounded rendering and simulation labels, not source/input-to-attempt provenance |

## Concrete gap (not a claim of a code defect)

- The projection observations carry `attempt_id`, producer, type and sequence; they do not carry a source digest, input-manifest digest, entrypoint or semantic-request fingerprint.
- The current `ResultReceipt` dataclass carries EffectId and attempt ID, evidence references/digests and artifact manifest. It does not expose a first-class immutable request-manifest reference/digest.
- `ArtifactManifestEntry` binds artifact bytes and producing attempt, which is useful but does not prove which submitted source/input produced them.
- Format-1 report includes a run ID but has no explicit semantic-request manifest digest or corrected-from relationship. It also accepts caller-supplied metadata and is not an authority boundary.
- Existing projection tests prove selected attempt-mismatch behavior. They do not establish end-to-end source/input binding, retry reconciliation or CASE-16 result isolation in a real host.

This is a **DOCUMENTED design-to-model traceability gap**, not evidence that a production host exists or that the current model is intended to be production-ready.

## Minimum neutral contract to carry forward

Before any host implementation is authorized, define one immutable, canonical request manifest per semantic request. At minimum it should bind:

1. logical command/effect identity and unique DispatchAttemptId;
2. exact submitted source byte length and cryptographic digest (not source text in the report);
3. a canonical input-file manifest: safe logical name, byte length and digest for each selected input, plus a digest of the ordered manifest;
4. entrypoint identity;
5. runtime identity/version and effective resource/policy revision, when selected by an authorized host;
6. a canonical request fingerprint over the above fields and an explicit manifest schema version.

The host must persist/reserve this manifest before dispatch. Accepted lifecycle and runtime observations must bind to the same attempt and manifest fingerprint. The immutable result receipt must reference the manifest version/digest, execution identity where available, ordered evidence and exact output artifact manifest. The user-initiated report should expose the attempt ID and manifest digest, plus an explicit unavailable marker when a field cannot be observed; it must not disclose source contents, input contents, credentials or unrelated files.

### Retry and correction rules

- **Transport retry:** same semantic request, same EffectId, same DispatchAttemptId and same persisted request fingerprint. Reconcile the original attempt; do not silently create another execution.
- **Correction / changed request:** changed source or input bytes, entrypoint, runtime, resource limit or effective policy creates a new semantic request and a new attempt under the canonical identity policy. Preserve the prior attempt and receipt; record an explicit correction/predecessor link. Never overwrite the old source snapshot, receipt or artifact.
- **Out-of-order completion:** each observation and output remains bound to its own attempt and manifest. UI ordering or completion time must not attach a late result to the newest editor contents. Use accepted coordinator sequence for evidence order, not client wall-clock ordering.
- **Ambiguous acknowledgement:** keep the original attempt UNKNOWN/RECONCILING until authoritative evidence resolves it. A retry response or missing provider lookup is not proof that the old attempt did not run.
- **Report-copy retry:** republish the same immutable receipt; do not rerun execution or mint a new attempt.

## Acceptance trace

| Existing obligation | Minimum observable proof in a future real host | Current disposition |
|---|---|---|
| LOOP-01 / first-run input | Explicitly selected source and input files produce a persisted request-manifest digest before dispatch | NOT IMPLEMENTED / NOT RUN |
| LOOP-07 | Report identifies exact attempt and manifest digest; missing fields remain unknown | Format 1 is a pure renderer; end-to-end binding NOT RUN |
| LOOP-09 | Prior receipt remains readable; corrected source creates a distinct attempt and receipt with predecessor link | Model concepts documented; product flow NOT RUN |
| CASE-13 | Lost acknowledgement reconciles the same effect/attempt/fingerprint without duplicate dispatch | Design specified; host/provider proof NOT RUN |
| CASE-16 | Two attempts completing in reverse order retain their own source/input manifests, receipts and artifacts | Acceptance requirement exists; real-host proof NOT RUN |

Suggested future deterministic tests (NOT RUN): same manifest plus transport retry retains attempt identity; changed source digest allocates a distinct request/attempt; changed input order/content changes the canonical manifest digest; a late result for attempt A cannot update attempt B's editor/result view; receipt and artifact mismatches fail closed; report-copy retry republishes the same receipt.

## Boundaries and resume

This addendum selects no runtime, provider, storage, transport, database or host. It does not claim cryptographic authenticity from a digest; producer authentication, durable atomic reservation, policy enforcement and concurrency control remain adapter responsibilities. It does not close LOOP/CASE acceptance, Issue #1 or C0.

No source, test, workflow, PR or canonical acceptance file changed. No code/fixture was executed; no device action, install, account, spend, private upload, hosted workload or deployment occurred. Preserve the existing Pyodios artifact and no-rerun rule. Keep C0 BLOCKED / INCOMPLETE and all live proof NOT RUN / NOT AUTHORIZED.

**Next:** continue source-only review against any remaining Issue #1 criterion that can be clarified without duplicating the completed host, security, candidate and lifecycle work. Any implementation or live proof requires a separate exact owner authorization.
