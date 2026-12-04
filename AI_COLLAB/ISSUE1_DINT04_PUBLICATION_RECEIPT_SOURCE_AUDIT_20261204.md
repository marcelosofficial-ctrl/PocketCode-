# Issue #1 — D-INT-04 publication/receipt source audit

**Date:** 2026-12-04  
**Status:** Unit 25 source-only audit at pinned HEAD; no owner decision inferred; NOT IMPLEMENTED / NOT RUN.  
**Scope:** Trace immutable receipt revision, destination, idempotency key, caller-supplied outcome and report bytes through the publication model and focused tests. This audit neither changes D-INT-04 nor authorizes code, test, format or key-scope changes.

## 1. Pinned sources

Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Audited HEAD: `6c1d49c11774563027a02b057f06c75ec624e9fd`

| Source | Blob SHA | Inspected surface |
|---|---|---|
| `scripts/result_receipts.py` | `fb35c47e5b423f2b56b6631095b24a595b0a8a18` | `ResultReceipt`, `PublicationAttempt`, receipt fingerprint/revision construction, `publish_report()` |
| `scripts/test_result_receipts.py` | `5ddf77b52c3e8419c13e99210a327e0a87d3405e` | receipt revision tests and publication retry/idempotency tests |
| `scripts/report_contract.py` | `2459137b6f8d4b6bfadd6218e5a9bd92e75b0817` | format-1 renderer and bounded field handling |
| `scripts/test_report_contract.py` | `85109f056009d65a274e9306deb39b68e1fefbd2` | verdict, escaping, simulated and output-bound tests |

This is a source inspection only. No formatter invocation or test execution occurred.

## 2. Actual receipt identity and revision behavior

`create_receipt()` builds a canonical mapping from revision key, effect/attempt IDs, contract version, outcome/projection and lifecycle/collection/cleanup fields, evidence references and digests, artifact manifest entries, uncertainty, creation time, predecessor/revision reason, and journal watermarks/conflicts. When `request_manifest_sha256` is supplied, it is validated and included; omission preserves the legacy fingerprint shape. Compact sorted-key JSON is SHA-256 hashed.

The immutable `ResultReceipt` stores a generated `receipt_id`, caller-provided `revision_key`, per-effect/attempt integer `version`, effect/attempt IDs, the projection/evidence/artifact fields, predecessor, timestamp, fingerprint as `receipt_sha256`, and optional request-manifest digest. Reuse of a revision key with the same fingerprint returns the prior receipt; changed content conflicts. A successor must extend the latest receipt for the same effect and attempt, and predecessor lineage cannot cross that pair.

Therefore, publication's `receipt_id` does select one immutable receipt object/revision in this in-memory store. It is not merely a floating pointer to “latest”. However, `publish_report()` neither accepts nor stores the explicit version, revision key, receipt hash, or a copied snapshot of the receipt. Its only receipt binding is the receipt ID existence check and that ID in the attempt record/index. The publication fingerprint does not include `receipt_sha256`.

## 3. Actual publication identity and retry behavior

`PublicationAttempt` contains only `receipt_id`, `destination`, destination-local `attempt_number`, `disposition`, `observed_at_ms`, and optional `idempotency_key`. It has no distinct PublicationAttemptId, report format, payload bytes, byte length, payload digest, receipt revision/hash field, host operation evidence, or acknowledgement.

`publish_report(receipt_id, destination, success, observed_at_ms, idempotency_key)`:
- rejects an unknown receipt, blank destination, blank supplied key, non-literal-boolean outcome and invalid observation time;
- maps the caller's boolean to `published` or `failed`;
- fingerprints only that disposition plus observation timestamp (a string of outcome and time);
- scopes a supplied key by the tuple (receipt ID, destination, idempotency key);
- returns the original attempt for an identical key/fingerprint, and rejects a changed outcome or timestamp under that key;
- with no key, records a new attempt each call;
- numbers attempts by receipt ID and destination, independent of the key.

Existing tests prove same-key/same-outcome/same-time replay, changed outcome/time conflict, a new key creating a second attempt on the same receipt, destination scoping, blank-key rejection, and failed-then-successful retry without creating another receipt. These are real model-level guarantees and should be preserved.

Important precision: the key's fingerprint includes observation time, so even a repeated operation result with a later timestamp is treated as changed request details. Conversely, a changed report payload is invisible: if the caller supplies the same boolean and timestamp, the model cannot detect that the bytes differ. A new key can record a retry but does not prove the retried content was identical.

## 4. Renderer and integration boundary

`format_report()` accepts an arbitrary caller-supplied mapping and emits format-1 text. It explicitly says the inputs are not authenticated. Its limits are character-based; it returns a Python string, not a receipt-derived immutable UTF-8 payload object. The current tests cover verdict precedence, simulated labeling, missing/empty values, newline escaping, program-reported checks and bounds. They do not connect a receipt revision to a rendered report.

There is no source seam in the inspected path that passes the resolved `ResultReceipt` into `format_report()`, computes and persists the exact rendered UTF-8 bytes/length/SHA-256, then supplies that identity to `publish_report()`. No report payload or receiver response is stored in `PublicationAttempt`.

## 5. Findings — concrete, non-duplicative gaps

1. **No receipt-to-rendered-payload binding:** the receipt is immutable and selected by ID, but no tested bridge proves that report text is a deterministic projection of that exact receipt revision/hash.
2. **No exact payload identity in publication:** same-key replay protects only caller-reported outcome/time. It cannot reject changed bytes, format, encoding, newline convention or truncation under the same publication identity.
3. **Outcome is caller assertion, not observed host evidence:** a literal boolean is type-checked but not authenticated. `published` therefore means the model recorded the caller's assertion; it does not prove a clipboard API succeeded.
4. **No recipient acknowledgement:** no receiver identity, acknowledgement state, or acknowledgement bound to a report digest exists. User paste or AI consumption remains unobservable.
5. **No publication identity distinct from the attempt tuple:** attempt number is derived within receipt/destination; no stable PublicationAttemptId is represented. This may be a contract-design gap, not a demonstrated defect in the current helper's limited scope.

Do not duplicate existing coverage for immutable receipt revisions, same-effect/same-attempt predecessor lineage, publication-key replay/conflict, new-key retry, destination scoping, basic type validation, or format-1 escaping/bounds.

## 6. Minimal future test delta — gated by D-INT-04

Once the owner decides receipt projection, exact serialization/UTF-8/newline rules, bounds, digest/length coverage, key scope and outcome vocabulary, the smallest new model coverage should test:
- same immutable receipt revision + same format + identical exact bytes yields stable byte length/digest and publication replay;
- same publication key with one changed payload byte, format identifier, or receipt revision conflicts according to the selected key scope;
- new publication key records a separate copy attempt while preserving the same receipt revision and payload identity;
- host-reported clipboard success/failure and selectable fallback are represented separately from caller request and recipient acknowledgement;
- an acknowledgement, if in scope, is accepted only when bound to the exact report digest and an identified receiver.

These are candidate assertions, not an approved schema or test authorization. Do not assume the key must include every listed dimension; D-INT-04 must choose the scope. Preserve format 1 until separately authorized.

## 7. Disposition and boundaries

**VERIFIED (source):** immutable receipt revision/fingerprint behavior; receipt-ID-scoped publication attempts; optional destination-scoped idempotency key; outcome/time fingerprint; tested replay/conflict/retry behavior; arbitrary-mapping format-1 renderer.

**DOCUMENTED GAP:** exact rendered payload identity is not linked across receipt → renderer → publication.

**UNKNOWN / NOT RUN:** production host clipboard result, selectable-text fallback, receiver acknowledgement, durable publication history and cross-app paste. No test, CI, device, runtime, provider or host validation was performed.

D-INT-04 remains OPEN. T7 remains BLOCKED pending all owner sub-decisions; T8 normative golden assertions remain BLOCKED. Issue #1 remains OPEN; C0 BLOCKED / INCOMPLETE. No code, tests, workflows, report format, key scope, canonical IDs or PRs changed. Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13; preserve the Pyodios artifact/no-rerun rule and owner-controlled PRs #2/#3/#4.
