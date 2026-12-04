DONE: Unit 27 — D-INT-03 current-attempt projection and history source audit.

Repository: marcelosofficial-ctrl/PocketCode-; branch: pocketcode-ai-workflow-director-research-2026-10-28. Audited source HEAD: d67b5d0c068fb4b39173cae79bc6154770fb38af. Startup set freshly read; INBOX_chatgpt.md has no new owner decision; Issue #1 remains OPEN with zero comments. D-INT-01..05 remain OPEN.

Created AI_COLLAB/ISSUE1_DINT03_CURRENT_ATTEMPT_PROJECTION_HISTORY_AUDIT_20261204.md (source commit 406b21cc4fe71f9fbe84623253aadbb40e877b39); INDEX entry committed as 97d92930298dad8583b6adbea937bc4ef4e5249f; NEXT_TASK completed Unit 27 and queued Unit 28 in commit 68093e93bac19e858554b6ff4dcf5c9bc88c9143.

Pinned sources: execution_projection.py f32237c; test_execution_projection.py cbd756c; fake_coordinator.py 6d1b82b; test_fake_coordinator.py bbfb846; fake_outbox.py bc31c2c; test_fake_outbox.py a99bf56; dispatch_reconciliation.py 165d141; test_dispatch_reconciliation.py 7bcfa95.

Finding: FakeOutboxStore has a private in-memory per-effect active-attempt selector. A new attempt becomes selected only after its predecessor is terminal and an explicit authorization flag is supplied. This does not resolve owner-defined durable/user-facing currentness or cross-attempt history. Per-attempt ID/fence rejection and journal-sequence ordering are present; reverse-completion current-view behavior is not established. D-INT-03 OPEN; T5 and cross-attempt T9 BLOCKED.

No code/tests/workflows/IDs/semantics changed. Tests, CI, device and host execution NOT RUN. Issue #1 remains OPEN; C0 BLOCKED / INCOMPLETE. Pyodios artifact/no-rerun and owner-controlled PR #2/#3/#4 preserved.

Next: Unit 28 — source-only D-INT-01 manifest canonicalization/versioning audit; inspect request_manifest.py, its tests and optional receipt digest binding. Do not invent canonical rules or tighten compatibility. T1/T2/T6 remain blocked pending owner decisions.
