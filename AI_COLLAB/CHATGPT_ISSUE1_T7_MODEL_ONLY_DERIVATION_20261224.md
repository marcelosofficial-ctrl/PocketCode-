# Issue #1 — T7 model-only derivation: publication binds exact report payload and receipt revision

Date: 2026-12-24  
Status: COMPLETE at abstract/model level only  
Authority: Owner-authorized T1–T7/T9 model-only derivation track; T7 only. No source/test edits; tests and CI NOT RUN.

## 1. Scope and evidence boundary

Starting checkpoint: live active-branch HEAD `b7b4f53942ce9f77e91b71a859fa992fc2dd20a8`. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`.

The governing row is T7, `test_publication_binds_exact_report_payload_and_receipt_revision`, in `AI_COLLAB/ISSUE1_DETERMINISTIC_INTEROPERABILITY_TEST_SPEC_20261204.md`. It requires: Render from immutable receipt projection; UTF-8 encode; publish to D with key K; retry identical payload; vary byte, format, receipt revision, destination and key separately. Stable bytes/length/SHA-256 for same receipt+format. Same K+payload replays same attempt. Changed payload/receipt/format conflicts per decided key scope. New key may retry copy without execution. No unselected source/private input leaks.

This is a model derivation only. Preserve format 1. No receiver acknowledgement without receiver evidence (D-INT-04 4C deferred). Exact golden bytes remain unauthorized (T8). Do not invent key-scope or serialization rules beyond the abstract assertions.

Reviewed source pins at HEAD:

| File | Blob SHA |
|---|---|
| `scripts/report_contract.py` | `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205` |
| `scripts/test_report_contract.py` | `94769a987c4981e20f423b400e01b3eeae8dde78` |
| `scripts/result_receipts.py` | `fb35c47e5b423f2b56b6631095b24a595b0a8a18` |
| `scripts/test_result_receipts.py` | `5ddf77b52c3e8419c13e99210a327e0a87d3405e` |

## 2. Existing model behavior and exact boundary

**Formatter.** `format_report` accepts an arbitrary mapping. It produces a bounded plain-text report (format 1) with escaping, truncation, and a `Request manifest:` line that shows a valid SHA-256, `unknown`, or `invalid`. Source text is never echoed. Output is deterministic for identical inputs. It does not consume a ResultReceipt or enforce that the mapping is a projection of one.

**Publication.** `ResultReceiptStore.publish_report` records a `PublicationAttempt` keyed by receipt_id + destination + optional idempotency_key. The fingerprint used for conflict detection is only `published|failed` + observation time. It does not accept, store, or compare rendered bytes, format version, length, or SHA-256 of the payload. A changed payload under the same key is not detected. Success/failure and time are caller-supplied. No execution is triggered. Receiver acknowledgement is absent.

**Receipt immutability.** Receipts are append-only with revision rules (same-effect/attempt, no fork). Publication is recorded against a receipt_id but does not pin the revision, the rendered bytes, or a digest of those bytes.

Existing tests cover caller-supplied outcome, idempotency replay, changed-result conflict on the coarse fingerprint, and destination-scoped keys. They do not cover exact rendered-byte binding.

## 3. T7 abstract assertions

| ID | Assertion | Disposition |
|---|---|---|
| T7-A | A publication must bind the exact rendered payload bytes (or their length + SHA-256) derived from an immutable receipt projection + format. | DERIVABLE |
| T7-B | Same receipt revision + same format produces stable bytes, length, and SHA-256. | DERIVABLE (formatter is deterministic for fixed input) |
| T7-C | Same idempotency key K + identical payload replays the same publication attempt; no second attempt is minted. | DERIVABLE; current key does not include payload |
| T7-D | Changed payload bytes, different receipt revision, or different format under the same K conflicts (or is rejected) according to the decided key scope. | DERIVABLE; concrete scope UNKNOWN |
| T7-E | A new key may start a fresh copy/share attempt of the same or a different payload without re-executing the original work. | DERIVABLE |
| T7-F | Publication never triggers execution; it is a copy/share record only. | VERIFIED in current model |
| T7-G | Unselected source text, private inputs, or non-projection fields must not appear in the rendered payload. | VERIFIED for format_report (no source echo); projection binding absent |
| T7-H | Receiver acknowledgement is out of scope until explicit evidence and owner decision (4C deferred). | PRESERVE |
| T7-I | Format 1 is preserved; any format-2 change is a separate versioned decision. | PRESERVE |
| T7-J | Unknown or mismatched receipt/format/payload leaves the publication UNKNOWN / fail-closed; do not invent a default payload. | DERIVABLE |

## 4. Minimal abstract scenario matrix

1. **Stable render:** Same receipt revision + format 1 → identical UTF-8 bytes, length, SHA-256.
2. **Idempotent publish:** Publish payload P with key K to destination D. Replay identical P+K+D → same attempt returned.
3. **Changed payload:** Same K, different bytes → conflict or rejection.
4. **Changed receipt revision:** Same K, different receipt version → conflict if key scope includes revision.
5. **Changed format:** Same K, format 2 vs 1 → conflict if key scope includes format.
6. **New key:** Different K for the same payload → new attempt; no execution.
7. **Different destination:** Same K and payload, different D → separate or conflicting per decided scope.
8. **Leak prevention:** Rendered payload contains only projection fields; source text absent.
9. **No acknowledgement:** Publication success is local record only; no receiver proof is claimed.

These are model expectations, not executable tests.

## 5. Required abstract publication model

The model needs:

- A pure render step that takes an immutable receipt projection + format and produces deterministic UTF-8 bytes (or a digest + length).
- Publication that records the exact payload identity (digest/length/format/receipt revision) together with destination and key.
- Idempotency that treats the full payload identity as part of the request fingerprint so a changed payload cannot silently reuse the attempt.
- Explicit key-scope decision (what is included: payload digest, receipt revision, format, destination) remains open; do not invent it.

## 6. Gaps and unresolved dependencies

- `format_report` accepts an arbitrary mapping, not a verified projection of a ResultReceipt.
- `publish_report` does not accept or bind rendered bytes, format, or payload digest.
- Idempotency fingerprint ignores payload content.
- Exact key scope, UTF-8 canonicalization edge cases, and golden-byte authorization remain UNKNOWN (related to T8 / D-INT-04).
- No durable publication store or receiver evidence.

## 7. Evidence and disposition

**VERIFIED:** Formatter is deterministic and does not echo source; publication records an attempt without re-execution; current idempotency is coarse (success+time only).  
**DERIVABLE:** T7-A..T7-J at abstract model level.  
**UNKNOWN / BLOCKED:** Concrete key scope, payload-binding representation, and golden-byte fixtures.  
**NOT RUN:** Tests, CI, provider calls, host operations. No source or test files edited.

T7 is complete as a model-only derivation, not implementation proof or Issue #1 acceptance. **Next authorized unit: T9 model-only extension** (artifact execution-attempt and receipt binding matrix). T8 remains unauthorized. Do not start T9 in this continuation. D-INT-04 4C deferred; U244 paused.
