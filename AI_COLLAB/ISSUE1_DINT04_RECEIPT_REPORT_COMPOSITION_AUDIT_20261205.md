# Issue #1 — D-INT-04 receipt-to-report composition and manifest propagation audit

**Date:** 2026-12-05  
**Status:** Exact-branch source-only trace; no code/test changes or execution.  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**Audited HEAD:** 7a2724a72066cb80eccf829c1923becde9266bca

## Finding

**VERIFIED:** the Request manifest report line is helper-level capability, not an established receipt-to-report composition path. The receipt model can store the optional digest, but the only non-test receipt-composition caller does not forward it; the formatter accepts an arbitrary mapping and has no receipt parameter.

## Pinned source and test map

| Path | Blob SHA | Relevant method/boundary |
|---|---|---|
| scripts/request_manifest.py | d48941370cfce9d746fa74f0c41dde2b6d349e9b | RequestManifest.public_view and build_request_manifest create/expose a digest from source bytes and ordered named inputs. |
| scripts/result_receipts.py | fb35c47e5b423f2b56b6631095b24a595b0a8a18 | ResultReceipt.request_manifest_sha256; ResultReceiptStore.create_receipt validates optional lowercase 64-hex input, fingerprints it when present and stores it. |
| scripts/fake_coordinator.py | 6d1b82b911a46963d571f1b78d5e64eaa816df72 | FakeCoordinator.create_result_receipt is the only non-test create_receipt caller; it forwards journal=self.journal but has no manifest parameter and does not forward one. |
| scripts/report_contract.py | a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205 | format_report(result) accepts a caller mapping, lexically validates request_manifest_sha256 and renders digest/unknown/invalid. It does not accept or resolve a receipt. |
| scripts/test_request_manifest_receipt.py | e89733c21c4ed0214d26b3b7e25c2b31e50a71b7 | Four direct-store tests: legacy omission, valid digest binding/source-text absence, changed-source influence on receipt hash, malformed digest rejection. |
| scripts/test_report_contract.py | 94769a987c4981e20f423b400e01b3eeae8dde78 | Two manifest report tests pass hand-built dictionaries directly to format_report. |
| scripts/test_fake_coordinator.py | audited at HEAD | test_receipt_binds_only_accepted_attempt_events_and_excludes_quarantine exercises coordinator receipt creation and journal evidence, but does not assert or supply a manifest digest. |

## Data-path conclusions

1. Manifest construction: build_request_manifest computes manifest_sha256; public_view exposes it. No audited script composes that value into an effect/attempt reservation.
2. Receipt binding: create_receipt(request_manifest_sha256=...) can bind a caller-provided digest into the immutable receipt fingerprint. The field is optional; no reservation lookup or manifest registry is consulted.
3. Coordinator composition: FakeCoordinator.create_result_receipt derives verdict/report state and accepted journal evidence, then calls create_receipt without the optional digest. Its receipt therefore leaves request_manifest_sha256 unset on this path.
4. Report rendering: format_report reads the digest only from its mapping argument. Tests demonstrate isolated rendering, not mapping construction from a ResultReceipt, coordinator output or receipt revision.
5. Publication/receiver: publication records receipt/destination/key and caller-supplied outcome/time; it does not consume rendered report bytes. Exact payload, UTF-8 byte length/digest and receiver acknowledgement are not established.

## Exact interpretation and limits

The repository demonstrates three disconnected capabilities: manifest digest construction, optional receipt digest binding, and lexical digest display. It does not demonstrate a continuous manifest → reserved attempt → receipt → report payload → publication/receiver chain. Do not infer that a receipt-bound digest reaches the report, that a report digest identifies exact rendered bytes, or that copy/publication proves recipient receipt.

This is a source-composition finding, not proof that a production host exists. The coordinator omission is visible in its signature and call arguments; this audit does not authorize a repair. Any future repair requires owner decisions for manifest/attempt authority and receipt semantics, plus a separately authorized code/test task. Preserve legacy optional receipt behavior and format 1 meanwhile.

## Evidence and disposition

- VERIFIED: source definitions, call signatures, call arguments and named test bodies at the pinned branch.
- NOT ESTABLISHED: runtime caller outside audited repository scripts, host/UI data path, exact rendered bytes, publication payload identity, recipient acknowledgement.
- NOT RUN: tests, CI, device, host, browser or provider execution.
- No code, tests, workflow, issue or PR changed; no owner policy, format migration or architecture choice inferred. Issue #1 remains OPEN; D-INT-01..05 remain OPEN; T2/T6 manifest-reservation binding and T7 exact report-payload identity remain BLOCKED. PR #2/#3/#4 untouched.
