DONE: Unit 57 — T8 format-1 historical source-pin revalidation.

Repository: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Unit 57 verified base HEAD: ccabe20e3d9bf978eb3608cf7226eeb6f4ce2297
Historical baseline commit: 1b0e8fa422a290a62989d60bfeb610ec8a788d4b

All three baseline pins match the historical commit's recursive tree exactly:
- scripts/report_contract.py — 2459137b6f8d4b6bfadd6218e5a9bd92e75b0817, 6,096 bytes.
- scripts/test_report_contract.py — 85109f056009d65a274e9306deb39b68e1fefbd2, 3,331 bytes.
- AI_COLLAB/ISSUE1_DETERMINISTIC_INTEROPERABILITY_TEST_SPEC_20261204.md — c7be681385f542255b292805f6d080170c784b7d, 9,125 bytes.

All three paths have drifted at the verified base HEAD:
- formatter a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205 (6,436 bytes);
- tests 94769a987c4981e20f423b400e01b3eeae8dde78 (4,364 bytes);
- spec 8fc685e1762850c40cb824eae4f5b87d87ae9fcf (12,771 bytes).
Formatter/test drift introduced by 06497fcfdd5d70339c8f43e9834b1930d8d37571 (caller-supplied lexical Request manifest display + two tests); spec crosswalk added by 7273c6a9efbfc7daa5f288fe62b046b9f3f8122d. Baseline remains a valid immutable historical snapshot only, not current-branch baseline or compatibility proof.

No formatter/test execution, exact-byte capture, golden assertion, code/test edit, owner decision or gate change. T8 exact bytes NOT CAPTURED; golden acceptance BLOCKED pending owner-approved target. D-INT-01..05 OPEN; T7 BLOCKED; Issue #1 OPEN; C0 BLOCKED / INCOMPLETE. Tests/CI/device/host NOT RUN. PR #2/#3/#4 untouched; preserve LOOP/CASE/D/OD IDs and Pyodios no-rerun.

Next: Unit 58 — source-only review T8 baseline and active inventory/decision documents for stale/misaligned claims conflating historical snapshot with current output or normative compatibility approval. Preserve historical pins and owner gates.
