DONE: Unit 58 — T8 historical/current compatibility wording audit.

Repository: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Base HEAD before Unit 58: ff56b01cff15d74b2f2aadc765020caf28e9e606
Historical baseline commit: 1b0e8fa422a290a62989d60bfeb610ec8a788d4b

Unit 57 verified all three baseline blob pins exactly at the historical commit; all three source paths have since drifted on the active branch (formatter/tests at 06497fc; specification crosswalk at 7273c6a).

Unit 58 source-only review identified and corrected stale/ambiguous wording in:
- ISSUE1_T8_FORMAT1_SOURCE_BASELINE_20261204.md: "current" now explicitly means behavior at the pinned historical revision.
- ISSUE1_INTEROPERABILITY_CONFORMANCE_GAP_TEST_INVENTORY_20261204.md: historical source inventory is recorded; exact rendered bytes remain NOT CAPTURED.
- ISSUE1_INTEROPERABILITY_DECISION_EVIDENCE_TRACEABILITY_20261204.md: removes implication that source pins are rendered bytes or a future capture remains unrecorded.
- ISSUE1_TASK_ATTEMPT_RECEIPT_INTEROPERABILITY_CONTRACT_20261204.md: T8 disposition distinguishes recorded source inventory from uncaptured rendered output.
- ISSUE1_DETERMINISTIC_INTEROPERABILITY_TEST_SPEC_20261204.md: replaces stale "capture baseline from current source" instruction with historical pin and owner-gated output status.
- Added ISSUE1_T8_HISTORICAL_CURRENT_COMPATIBILITY_WORDING_AUDIT_20261205.md (487 words).

Decision register and owner packet checked for alignment; their owner-decision boundaries remain unchanged. Unit 59 will reconcile their T8 wording explicitly.

T8 exact rendered bytes NOT CAPTURED; golden acceptance BLOCKED pending owner-approved compatibility target. T7 BLOCKED. D-INT-01..05 OPEN; Issue #1 OPEN; C0 BLOCKED / INCOMPLETE. No owner decision, format, migration, verdict precedence or gate changed. No code/tests/workflows/issues/PRs changed. Formatter/tests NOT RUN; CI/device/host NOT RUN. PR #2/#3/#4 untouched. Preserve LOOP-01..14, CASE-01..16 and OD-01..13.

Next: Unit 59 — reconcile T8 wording in owner response packet and decision register, preserving D-INT-04 choices and gates.
