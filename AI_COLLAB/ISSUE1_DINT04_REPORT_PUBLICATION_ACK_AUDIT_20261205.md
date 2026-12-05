# Unit 54 — report publication call-site and acknowledgement audit

Date: 2026-12-05  
Repository: marcelosofficial-ctrl/PocketCode-  
Branch: pocketcode-ai-workflow-director-research-2026-10-28  
Audited source HEAD: 3080265ef034d93d6b9e52dc9a293d5dbc92fb09

## Scope and method

Inspected the active-branch recursive Git tree (373 entries) and all 21 Python files under `scripts/` by exact blob. Searched source and tests for `publish_report`, `PublicationAttempt`, `publication_attempts`, `format_report`, and related report/receipt identity and acknowledgement terms. Pins below are the exact audited blobs. This is static source inspection only.

## Call-site inventory

| Path / blob | Exact finding |
|---|---|
| `scripts/result_receipts.py` — `fb35c47e5b423f2b56b6631095b24a595b0a8a18` | Only production definition: `ResultReceiptStore.publish_report(receipt_id, destination, *, success, observed_at_ms, idempotency_key=None)`. No other production script calls it. |
| `scripts/test_result_receipts.py` — `5ddf77b52c3e8419c13e99210a327e0a87d3405e` | Direct store tests exercise failure then retry on the same receipt; unknown receipt rejection; same-key replay; changed-result rejection; new-key retry; destination-scoped keys; empty-key rejection. |
| `scripts/test_fake_coordinator.py` — `bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271` | One integrated model test creates a coordinator receipt, releases an artifact, then directly records failed clipboard publication, same-key replay and a successful retry. It does not render or pass report bytes. |
| `scripts/report_contract.py` — `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205` | Defines `format_report(result: Mapping[str, Any]) -> str`; it returns a string from caller-supplied metadata. It has no publication/store/receipt input. |
| `scripts/test_report_contract.py` — `94769a987c4981e20f423b400e01b3eeae8dde78` | Formatter tests pass hand-built mappings; no test joins formatter output to a publication call. |

The remaining 15 Python files in `scripts/` contain no `publish_report`, `PublicationAttempt`, `publication_attempts` or `format_report` references.

## What publication records

`publish_report` first requires an existing receipt ID and non-empty destination, validates a literal boolean outcome, non-negative integer observation time, and optional non-empty idempotency key. Its fingerprint is only `published|failed:observed_at_ms`. A supplied key is scoped to the tuple (receipt ID, destination, key); an identical fingerprint returns the original attempt, while changed outcome/time under that key conflicts. A new key records the next attempt number for that receipt/destination.

`PublicationAttempt` contains only receipt ID, destination, attempt number, disposition, observed time and optional idempotency key. The method receives no report string/bytes, format version, byte length, payload digest, receipt revision key/version/digest, receiver identity, or acknowledgement object. It records a caller-reported boolean outcome; it does not itself perform clipboard/share I/O or independently observe a recipient.

## Identity and acknowledgement distinctions

- **Attempt idempotency — VERIFIED in model:** replay and conflict behavior is keyed to receipt + destination + caller key, with outcome/time fingerprint. A distinct key creates another attempt.
- **Receipt reference — VERIFIED in model:** publication points to a receipt ID. The API does not accept a receipt revision/version/digest; it does not resolve the selected receipt revision into publication content.
- **Payload identity — NOT ESTABLISHED:** no rendered report bytes, immutable payload snapshot, format identifier, byte length or SHA-256 is supplied, stored, compared or replay-bound by publication.
- **Report generation — separate model seam:** formatter returns a string from a mapping, but no production composition calls it and then publishes that exact return value. No persisted/reused exact-byte evidence is present.
- **Recipient acknowledgement — NOT ESTABLISHED:** `success=True` is an input to the model, not a receiver-signed/identified acknowledgement or independently verified copy/share result. The tests assert model records, not recipient read-back.

## Gate disposition

Unit 54 strengthens the D-INT-04/T7 evidence boundary: publication-attempt idempotency is not exact report-payload identity, and neither proves recipient acknowledgement. T7 remains BLOCKED; T8 exact format-1 bytes/golden remain NOT CAPTURED. Unit 53's manifest→receipt→formatter disconnection remains unchanged. No owner choice, implementation, acceptance closure, or production-host claim is inferred.

Tests, CI, device, host and live copy/share actions: **NOT RUN**. No code, test, workflow, issue or PR changes.
