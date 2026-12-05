DONE: Unit 28 — D-INT-01 manifest canonicalization and versioning source audit.

Repository: marcelosofficial-ctrl/PocketCode-; branch: pocketcode-ai-workflow-director-research-2026-10-28. Audited exact source HEAD: 2fc66acc8256748273005af0f4eef9af80af0394. Startup files freshly read; INBOX_chatgpt.md has no new owner decision; Issue #1 remains OPEN with zero comments. D-INT-01..05 remain OPEN.

Created AI_COLLAB/ISSUE1_DINT01_MANIFEST_CANONICALIZATION_VERSIONING_AUDIT_20261204.md (source commit 608b118fbcc4ee7f424317da26af86eee1c86307); INDEX entry committed as ddacd8e5196ce6a29e73eff9c4562bc2b7eff9cd; NEXT_TASK completed Unit 28 and queued Unit 29 in commit 78b0b03eef5bcb7dcf16dd29ca3102f018f4139b.

Pinned sources: request_manifest.py d489413; test_request_manifest.py e58becce; result_receipts.py fb35c47; test_request_manifest_receipt.py e89733c; test_result_receipts.py 5ddf77b. Compared D-INT decision register, T1/T2/T6 spec, interoperability contract and traceability matrix.

Findings: raw source bytes and ordered input name/length/SHA-256 records feed the manifest digest chain; no schema/canonicalization version, public canonical byte vector, entrypoint/runtime/policy identity or command/effect/attempt identity exists. Names reject separators and outer whitespace but do not define duplicate/case/Unicode/dot-segment/control/length rules; empty source/content are accepted; malformed input collection/pair handling is not explicitly validated. Receipt digest inclusion is optional and syntax-checked; it contributes to receipt fingerprint when supplied, but is not verified against a manifest reserved to the effect/attempt. Omission preserves legacy receipt hash shape.

D-INT-01 remains OPEN; T1/T2/T6 remain BLOCKED, as do dependent T3/T4 assertions that require stable manifest semantics. No canonicalization or compatibility policy inferred. No code/tests/workflows/IDs changed. Tests, CI, device and host execution NOT RUN. Issue #1 remains OPEN; C0 BLOCKED / INCOMPLETE. Pyodios artifact/no-rerun and owner-controlled PR #2/#3/#4 preserved.

Next: Unit 29 — source-only D-INT-02 attempt creation/reservation/redelivery/correction-authority audit. Inspect fake_outbox.py, fake_coordinator.py, dispatch_reconciliation.py and focused tests; distinguish supplied IDs, internal selectors, replay and new attempts, authorization flags and correction lineage. Do not add an allocator or infer user authority. Keep T2/T3/T4/T6 BLOCKED; no code/tests/execution or adapter proof.
