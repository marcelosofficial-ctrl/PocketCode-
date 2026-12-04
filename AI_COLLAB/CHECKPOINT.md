DONE: Unit 24 — owner-response intake and T8 format-1 source baseline inventory.

Re-fetched the active branch startup set and verified live HEAD before work. `INBOX_chatgpt.md` contains no newer owner answer (1,064 words); live Issue #1 remains OPEN with zero comments. No D-INT-01..05 decision was inferred, and T1–T9 gates were not relaxed.

Added `AI_COLLAB/ISSUE1_T8_FORMAT1_SOURCE_BASELINE_20261204.md` (source-only inventory). Pinned formatter source revision: commit `1b0e8fa422a290a62989d60bfeb610ec8a788d4b`; formatter blob `2459137b6f8d4b6bfadd6218e5a9bd92e75b0817`; focused test blob `85109f056009d65a274e9306deb39b68e1fefbd2`. The note records report sections/order, verdict precedence, simulation behavior, escaping, character-based limits and the seven verdict/four rendering tests visible in source.

Important boundary: this is not an executed formatter capture. Exact rendered bytes are NOT CAPTURED / NOT RUN; no normative golden vectors or compatibility target are approved. T8 remains source-inventoried only, with normative golden assertions BLOCKED. T7 and other dependent cases remain BLOCKED as recorded in the decision register and Unit 23 audit.

Commits:
- Source baseline: `d2628eaae1307ddcdc680d30827038e2d4841be7`
- INDEX: `f9ebbc4f38956149d2b0a79c05d734d094202d15`
- NEXT_TASK: `a24fea4310b6f86a10206afc2c94547264441484`

No source, tests, workflows, canonical IDs, PRs, report format or acceptance criteria changed. No tests/CI/device actions, installation, account, workload, deployment or spend. Pyodios artifact preserved/no rerun; PRs #2/#3/#4 remain owner-controlled. Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13. Issue #1 OPEN; C0 BLOCKED / INCOMPLETE.

Next: Unit 25 — source-only D-INT-04 publication/receipt path audit at a pinned HEAD. Map current receipt revision, destination, key, caller outcome and report-byte behavior to actual implementation/tests; identify only concrete, non-duplicative gaps. Do not change key scope, format, code or tests; keep T7 BLOCKED.
