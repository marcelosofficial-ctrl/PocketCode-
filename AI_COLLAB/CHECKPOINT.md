DONE: Unit 63 — active T8 formatter/test delta audited against historical pins and deterministic spec.

Repository: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Unit 63 starting HEAD: 3a443ed071b3cd3bad67700eac473a0807691ead

Verified source pins:
- Historical commit: 1b0e8fa422a290a62989d60bfeb610ec8a788d4b.
- Historical formatter/test blobs: 2459137b6f8d4b6bfadd6218e5a9bd92e75b0817 / 85109f056009d65a274e9306deb39b68e1fefbd2.
- Active formatter/test blobs: a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205 / 94769a987c4981e20f423b400e01b3eeae8dde78.

Findings:
- Active formatter adds lowercase 64-hex request-manifest validation and inserts a Request manifest line after Run ID, retaining Report format: 1. Historical formatter has no such line.
- Active test file adds two tests for valid digest display/source non-disclosure and missing/malformed values. Existing verdict, simulated, escaping and bounds coverage is unchanged. Static method inventory: 13 active vs 11 historical; NOT an execution result.
- This is an additive format-1 byte-shape delta. Compatibility is unresolved, not declared accepted or rejected; owner-approved compatibility target remains required.
- Digest is caller-mapping input; tests do not establish receipt/publication/payload/receiver binding. T7/T8 gates remain.
- Deterministic spec T8 row clarified; audit added/indexed as ISSUE1_T8_ACTIVE_FORMATTER_TEST_DELTA_AUDIT_20261205.md.

Status: historical pins unchanged; active pins separately verified; exact rendered bytes NOT CAPTURED; golden fixture NOT CREATED; T8 golden BLOCKED pending owner target and separate authorization. D-INT-04 A/B/C unselected; T7 BLOCKED; Issue #1 OPEN; C0 BLOCKED / INCOMPLETE.

No code/tests/workflows/issues/PRs changed. Formatter/tests, CI, device and host NOT RUN. No compatibility decision, format/migration, payload/key contract, acknowledgement policy, verdict precedence or acceptance gate changed. PR #2/#3/#4 untouched. Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13.

Commits:
- 558ce42a8c0336b0e9e99c34f3ac86315d67a825 — T8 source/test delta audit and spec clarification.
- a84c48856cd33cad1429c5265c00e67dec15131f — INDEX, START_HERE and NEXT_TASK continuity.

Next: Unit 64 — cross-check additive format-1 field against owner response packet, decision register and conformance inventory; source-only, preserve owner gate, no rendered-byte capture or execution.
