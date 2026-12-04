# Issue #1 — report-copy truthfulness and publication provenance review

**Updated:** 2026-12-04  
**Status:** source-only review; DOCUMENTED gap, NOT IMPLEMENTED / NOT RUN.  
**Scope:** LOOP-07/08/11, CASE-12, and the report-publication portion of the execution/receipt contract. This note does not change canonical acceptance or authorize implementation.

## Finding

PocketCode has a bounded format-1 text renderer, an immutable in-memory result-receipt model, and an append-only publication-attempt model. They are not yet joined by an inspectable content-provenance contract.

The formatter accepts a caller-supplied mapping and explicitly does not authenticate it. The receipt now optionally binds `request_manifest_sha256`, but the formatter does not consume a receipt and the publication attempt does not bind the rendered report bytes to that receipt. `publish_report()` accepts a caller-supplied boolean `success` and records `published` or `failed`; the model does not establish what exact text was copied or whether a receiving AI/user actually received or pasted it.

This is a **DOCUMENTED design-to-model traceability gap**, not proof of a production clipboard defect. The audited branch still has no executable PocketCode host/copy integration; no real copy action or recipient acknowledgement was observed.

## Source-pinned baseline

Sources were fetched from branch `pocketcode-ai-workflow-director-research-2026-10-28`, HEAD `f72c55291fb64dabdef966ae34c9688dfeac7fb5`, on 2026-12-04.

| Source | Blob SHA | Relevant behavior |
|---|---|---|
| `PRODUCT/EXECUTION_LOOP_ACCEPTANCE.md` | `c6714c27db52b2962fe8d1c7e6a16829d46a8338` | LOOP-07 report fields; LOOP-08 primary Copy result plus selectable-text fallback; LOOP-11 report privacy; CASE-12 copy after failed/incomplete run |
| `scripts/report_contract.py` | `2459137b6f8d4b6bfadd6218e5a9bd92e75b0817` | Format-1 bounded renderer; consumes a mapping and states that inputs are not authenticated |
| `scripts/test_report_contract.py` | `85109f056009d65a274e9306deb39b68e1fefbd2` | Tests verdict rules, simulated label, field escaping, bounds and check provenance; not a receipt-to-copied-bytes integration test |
| `scripts/result_receipts.py` | `fb35c47e5b423f2b56b6631095b24a595b0a8a18` | Immutable in-memory receipt, optional request-manifest digest, and PublicationAttempt model |
| `scripts/test_result_receipts.py` | `5ddf77b52c3e8419c13e99210a327e0a87d3405e` | Tests same-receipt copy retry and publication idempotency, but not exact report payload identity |
| `AI_COLLAB/EXECUTION_EVIDENCE_AND_RECOVERY_CONTRACT_20261106.md` | `4b8dbc58e5059fea7d44a654cbf07a22b9b9ccfe` | Separates publication/copy from execution and artifact release; retry should republish the same receipt, not rerun |
| `AI_COLLAB/REPORT_PROJECTION_V2_MIGRATION_AND_ACCEPTANCE_20261112.md` | `7728aed04147cde6f21b101dda5d601910c3021d` | Keeps format 1 legacy; future renderer should consume a resolved, versioned projection |
| `AI_COLLAB/ISSUE1_SEMANTIC_REQUEST_ATTEMPT_PROVENANCE_TRACE_20261204.md` | `6ceb2bfcc1afab8fdcacb0b86b15a198f2ff5429` | Defines semantic-request manifest and attempt/correction provenance; report handoff remains a host obligation |

## Confirmed source behavior

### Format-1 renderer

- Emits a fixed format-1 label, run ID, verdict, lifecycle status, runtime, exit code, duration, evidence-source label, task summary, checks, bounded stdout/stderr, output-file names/sizes, truncation markers and notes.
- Unknown status and unavailable fields are rendered conservatively; simulated input is explicitly labelled and cannot produce PASS.
- `classify_verdict` is a pure two-field rule over caller-supplied lifecycle status and exit code. The formatter does not authenticate run ID, runtime, evidence source, checks, file metadata or status.
- The report does not expose a first-class ResultReceiptId/revision/hash, DispatchAttemptId, report-format-to-receipt binding, or the optional request-manifest digest.

### Receipt and publication model

- `ResultReceipt` is frozen and contains EffectId/attempt ID, evidence references/digests, artifact manifest, uncertainty, revision lineage and receipt hash. Current source optionally stores `request_manifest_sha256`; when supplied, it is validated and included in the canonical receipt fingerprint. Omitting it preserves the legacy fingerprint shape.
- `PublicationAttempt` contains only receipt ID, destination, attempt number, disposition, observation time and optional idempotency key.
- `publish_report(receipt_id, destination, success, observed_at_ms, idempotency_key)` checks that the receipt exists and that the supplied fields have expected basic types. It records `published` or `failed` from the caller's boolean.
- Its idempotency fingerprint binds that disposition and observation time under (receipt, destination, idempotency key). It does not bind report format, rendered text bytes, byte length, report digest or receipt hash.
- Tests prove a failed publication followed by a new-key retry can create attempt 2 for the same receipt without creating another receipt. Same-key replay returns the prior attempt; changing its recorded result/time conflicts. They do not prove that both attempts used identical report bytes or that a user/AI received the text.

## Gap and interpretation

1. **Receipt-to-report binding is absent.** A receipt can carry the semantic request digest, but no current renderer interface accepts that receipt or emits a receipt ID/hash and request digest. A run ID supplied in a mapping is not proof of linkage to the immutable receipt.
2. **Publication records an asserted outcome, not payload evidence.** The model trusts the caller's `success` boolean. The publication event does not identify the exact UTF-8 report payload or format version that the host attempted to copy.
3. **Clipboard success is not recipient acknowledgement.** Even a real platform clipboard-write success can establish only that the write operation reported success. It cannot prove the user pasted the text into another app or that an AI consumed it. Do not use `published` as shorthand for recipient receipt.
4. **Fallback is not represented.** LOOP-08 requires selectable text when clipboard access fails. The publication model records a destination and boolean, but does not record that selectable fallback was made available or that the user selected/copied it.
5. **Privacy remains an independent obligation.** The formatter bounds output and fields, but this does not prove a real host excludes secrets, unrelated files or unselected source/input content. LOOP-11 remains NOT RUN.

The current helper separation is deliberate: do not add authentication to a pure formatter or treat a Python type, digest or caller-supplied flag as an authority boundary.

## Minimum future contract to review before implementation

After a separate owner-approved source/test gate and an actual host exists, consider a report snapshot derived from one exact immutable receipt revision. It should identify:

- ResultReceiptId, receipt revision/hash, EffectId and DispatchAttemptId;
- report format/schema version and exact rendered UTF-8 byte length plus SHA-256;
- the request-manifest digest when present, otherwise an explicit unavailable marker;
- a bounded, privacy-reviewed report payload generated only from the resolved receipt/projection, not arbitrary UI or script fields;
- a distinct PublicationAttemptId, destination, attempt number, idempotency key and observed operation result.

Keep operation stages semantically narrow: report prepared; clipboard write requested; clipboard write reported successful/failed; selectable-text fallback available. A separate recipient/client acknowledgement may be recorded only if the recipient actually returns evidence bound to the exact report digest. User paste into another app is normally unobservable and must remain UNKNOWN / NOT OBSERVED.

A retry should reuse the same receipt revision, format version and exact report digest. A changed report payload is not a replay under the same idempotency identity. Copy/report retry must never rerun execution or mint a new DispatchAttemptId. Keep report publication separate from artifact release and from execution PASS/FAIL.

## Acceptance trace and disposition

| Obligation | Minimum future proof | Current status |
|---|---|---|
| LOOP-07 diagnostics | Report fields derive from accepted evidence for the exact run/attempt/receipt; unknowns stay explicit | Format-1 helper only; host binding NOT RUN |
| LOOP-08 handoff | User-initiated bounded report copy; selectable-text fallback; report bytes linked to receipt | Static/proposed; real copy integration NOT RUN |
| LOOP-11 privacy | Synthetic canary and selected-file tests prove no secrets/unrelated files leak into report | NOT RUN |
| CASE-12 failed/incomplete copy | Actual failed/incomplete lifecycle and uncertainty survive report generation and copy | Pure helper tests only; host path NOT RUN |
| Correction/retry | Copy retry reuses same immutable receipt/report bytes; corrected execution remains a new attempt | Receipt retry model exists; payload equality/host proof NOT RUN |

**VERIFIED:** the source behavior and test scope described above are present at the pinned blobs.  
**DOCUMENTED:** the contract requires one obvious user-initiated copy action and a selectable fallback.  
**INFERRED:** binding exact report bytes to a receipt revision is the smallest useful provenance bridge before product integration.  
**UNKNOWN / NOT RUN:** production renderer call path, clipboard API behavior, selectable fallback, recipient receipt, privacy canary, host persistence and cross-app paste. No tests were executed in this review.

Issue #1 remains OPEN; C0 remains BLOCKED / INCOMPLETE. D-004 remains active and D-005/D-006 remain $0. No source/test/workflow/PR changes, code execution, device action, installation, account, spend, private upload, hosted workload, runtime/provider/host selection or deployment occurred.
