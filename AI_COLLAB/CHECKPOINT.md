DONE: Unit 61 — T8 conformance inventory and decision-matrix wording audit.

Repository: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Unit 61 starting HEAD: 2ab555dc75b467444edfea8ab72e93ee0831a74a

Scope and findings:
- Audited all T8 references in the conformance gap/test inventory and decision/evidence matrix against the historical pins, Units 57–60 audits, owner packet and decision register.
- Corrected the inventory dependency boundary: D-INT-04 gates T7 and T8 golden compatibility assertions, not recording the already-established historical source inventory.
- Inventory T8 row correctly separates the 06497fc formatter source delta and historical source pins from exact rendered bytes; exact bytes NOT CAPTURED and golden acceptance BLOCKED pending the owner-approved compatibility target.
- Matrix D-INT-04 row, dependency order and disposition already correctly distinguish source inventory/source delta from rendered bytes and preserve T7 payload/key semantics separately. No matrix edit required.
- Added audit: AI_COLLAB/ISSUE1_T8_CONFORMANCE_MATRIX_WORDING_AUDIT_20261205.md; indexed it and updated queue continuity.

Status: historical source inventory RECORDED; pins unchanged; exact rendered bytes NOT CAPTURED; T8 golden acceptance BLOCKED; D-INT-04 A/B/C unselected; T7 BLOCKED; D-INT-01..05 OPEN; Issue #1 OPEN; C0 BLOCKED / INCOMPLETE.

No owner choice, format, migration, payload contract, acknowledgement policy, verdict precedence or acceptance gate inferred. No source pins refreshed; no rendered bytes/golden fixture captured; formatter/tests, CI, device and host NOT RUN. No code/tests/workflows/issues/PRs changed. PR #2/#3/#4 untouched. Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13.

Next: Unit 62 — cross-check T8 wording in the historical source baseline and deterministic test specification; preserve pins and owner gate; source-only.
