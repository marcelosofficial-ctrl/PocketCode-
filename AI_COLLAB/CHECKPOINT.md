DONE: Unit 62 — T8 historical baseline and deterministic test-spec cross-check.

Repository: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Unit 62 starting HEAD: 1f83c5bc580db9cc90e5c6d76c7e93375ded2d1f

Scope and findings:
- Clarified the baseline's “current formatter” and “current test file” references as observations at the pinned historical revision.
- Found that the deterministic spec's active T8 crosswalk incorrectly reused historical formatter/test blob prefixes. Re-fetched active branch files and corrected the prefixes to formatter a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205 and tests 94769a987c4981e20f423b400e01b3eeae8dde78.
- Preserved historical commit 1b0e8fa422a290a62989d60bfeb610ec8a788d4b and historical formatter/test/spec blobs 2459137b6f8d4b6bfadd6218e5a9bd92e75b0817, 85109f056009d65a274e9306deb39b68e1fefbd2 and c7be681385f542255b292805f6d080170c784b7d.
- Deterministic spec's owner approval and separate authorization gates already aligned; no additional spec policy change was needed. Added audit ISSUE1_T8_BASELINE_SPEC_CROSSCHECK_20261205.md and indexed it.

Status: historical source pins RECORDED and unchanged; active T8 pins corrected; exact rendered bytes NOT CAPTURED / NOT RUN; golden acceptance BLOCKED pending owner-approved compatibility target and representative inputs. D-INT-04 A/B/C unselected; T7 BLOCKED; T8 golden BLOCKED; Issue #1 OPEN; C0 BLOCKED / INCOMPLETE.

No owner choice, format, migration, payload/key contract, acknowledgement policy, verdict precedence or acceptance gate changed. No code/tests/workflows/issues/PRs changed. Formatter/tests, CI, device and host NOT RUN. No rendered-byte capture or golden fixture. PR #2/#3/#4 untouched. Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13.

Commits:
- 529712fd904f5344a1f1522f359839d31b9a7ebb — baseline wording, deterministic-spec active pins, Unit 62 audit.
- 1c0202a845728ab78dd8f85714b473ad9016a90f — INDEX, queue and NEXT_TASK continuity.

Next: Unit 63 — audit active formatter/test source delta against historical T8 pins and deterministic T8 assertions; source-only, no execution or golden capture.
