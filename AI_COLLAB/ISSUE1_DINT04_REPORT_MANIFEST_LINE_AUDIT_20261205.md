# D-INT-04 report manifest-line and format-1 delta audit

**Date:** 2026-12-05  
**Scope:** Source-only reconciliation of commit `06497fc` against D-INT-04/T7/T8 evidence. No code, test, workflow, issue, PR or owner-decision changes.

## 1. Pinned active source

- Formatter: `scripts/report_contract.py`, blob `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205`.
- Report tests: `scripts/test_report_contract.py`, blob `94769a987c4981e20f423b400e01b3eeae8dde78`.
- Publication model: `scripts/result_receipts.py`, blob `fb35c47e5b423f2b56b6631095b24a595b0a8a18`.
- Delta commit: `06497fcfdd5d70339c8f43e9834b1930d8d37571`; documentation baseline HEAD: `b8198e370e1ce0bd55e27e3b0ff7bea17cbcde1f`.

## 2. Formatter behavior

`format_report(result)` accepts an arbitrary caller-supplied mapping. The new field appears after Run ID; the header remains `Report format: 1`. Absent or empty digest values render `unknown`; strings matching lowercase `^[0-9a-f]{64}$` render unchanged; all other values render `invalid`.

This is lexical validation, not digest computation. The formatter does not recompute SHA-256 over source, inputs or a manifest; authenticate the supplied value; verify receipt membership; or establish producer provenance. It avoids echoing malformed input and does not render source/script mapping fields. Existing character-count bounds, verdict precedence and escaping are unchanged by this patch.

## 3. Added tests and limits

The added methods are `test_report_shows_manifest_digest_and_never_source_text` and `test_missing_manifest_is_unknown_and_bad_digest_is_not_echoed`. They assert the digest line, `unknown`/`invalid` placeholders and non-echo of source text or malformed input. They do not assert complete report bytes, UTF-8 sequence/length, rendered-report digest, receipt/revision membership, publication payload binding, acknowledgement or consumer compatibility.

Static inspection finds seven verdict and seven report test methods (14 total); this is not an execution result. The 06497fc commit message states 14 local report tests passed, but Unit 52 did not independently run or verify it.

## 4. Publication remains separate

`PublicationAttempt` stores receipt ID, destination, attempt number, disposition, observation time and optional idempotency key. `publish_report` receives receipt ID, destination, caller-supplied success/time and optional key. Its idempotency fingerprint covers the supplied outcome/time and is scoped to receipt, destination and key.

The method receives no rendered report, format, bytes, byte length or digest. Existing replay/retry tests cover key reuse and outcome/time behavior, not identity of the exact report payload. No receiver acknowledgement bound to a report digest is represented. The manifest display line therefore does not close the receipt-to-publication boundary.

## 5. T7/T8 and owner boundary

- **T7 remains BLOCKED — D-INT-04.** Receipt projection, deterministic serialization, byte bounds, payload digest/length, publication-key scope and acknowledgement contract remain unresolved.
- **T8 source delta is documented, not captured as rendered bytes.** Historical source commit/blob pins remain valid historical identities. Exact current report output bytes remain NOT CAPTURED.
- **Golden compatibility acceptance remains BLOCKED.** No compatibility target, freeze policy, format evolution, migration or normative fixture is inferred from a patch retaining the format-1 marker.
- D-INT-04 remains OPEN; Issue #1 remains OPEN; C0 remains BLOCKED / INCOMPLETE.

No tests, CI, device or host action was run. No runtime/provider/host/storage/transport choice, spend, Pyodios rerun or owner-controlled PR change occurred. Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13.
