# NEXT TASK — PocketCode

Updated 2026-12-06. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`. Fetch live HEAD before work.

## Current state

Units 90–97 are DONE; see START_HERE_AI.md and CHECKPOINT.md for full sequence and commit pins. Unit 98 is DONE: Clear availability is a single derived projection of committed inventory inside renderFiles; no handler writes clearButton.disabled directly. Accepted append/repeat status distinguishes batch additions from resulting inventory count. Rejection, cancellation and empty-selection feedback derive unchanged counts from the preserved selected array. Clear empties state, rerenders the empty list/disabled control, then announces zero remaining. Six mutation regressions added (123 test methods by static count only). Static checker/tests NOT RUN. Browser, keyboard, screen-reader, device and CI validation NOT RUN. Next: Unit 99 — audit accessible control relationships and state descriptions for editor, picker, inventory and Clear across responsive/empty/populated states; source-only.

## Slice 1 — approved scope and behavior

The owner approved bounded source/test changes for a dependency-free, static, phone-first task-intake preview. It provides:
- Editable Python draft with illustrative starter text only; 65,536 UTF-16 code-unit limit.
- Explicit user-selected `.txt`/`.csv` filename-extension checks only; MIME labels and file contents are not inspected or read.
- Metadata-only inventory of filename and exact byte size; selected files are not attached to source or available to Python.
- Combined limits: five entries, 256 KiB per file and 1 MiB total. Re-selecting intentionally adds another entry.
- Named semantic list with a visible heading; empty placeholder and populated rows are list items. The list itself is not a live region. One polite/atomic task-status region announces chooser outcomes; copy feedback uses a separate polite/atomic region.
- Permanently disabled Run and fixed generic selectable/copyable example handoff unrelated to current draft.
- Source and selected-file metadata exist in page memory only; reload/leave discards them.

No Python execution, file-content reads, upload, network, persistence, fake IDs/results/artifacts, runtime/provider/framework/API/storage/transport/host choice, deployment, Actions run, spend or device action is part of Slice 1. Later slices require separate owner decisions.

## Historical architecture and evidence (Units 53–72)

T7/T8 reconciled manifest→receipt→report propagation, publication payload identity, report acknowledgement, historical versus active format-1 source, digest-validation claims, golden-byte wording and owner-decision dependencies. The active formatter's `Request manifest:` addition is source evidence only. D-INT-04 still requires owner decisions on exact baseline/output target, format-version policy and bounded golden-byte capture. T7 BLOCKED; T8 rendered bytes NOT CAPTURED/golden acceptance BLOCKED. No architecture/runtime/host decision inferred.

## Durable gates and safety boundaries

- Issue #1 OPEN: “MVP gate: prove a safe Python run-and-inspect workflow”; all seven acceptance criteria unchecked. This preview does not establish an executable PocketCode host/runtime adapter.
- $0 only. No paid accounts, trials, billing, provider workloads, public execution endpoint or spend.
- Preserve the Pyodios artifact; do not rerun. Native comparator and actual PocketCode host remain unestablished.
- D-INT-04 OPEN; T7 BLOCKED; T8 rendered bytes NOT CAPTURED/golden acceptance BLOCKED.
- Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13 exactly. PR #2/#3/#4 remain untouched.
- Static source assertions are not browser, runtime, accessibility or security proof. No CI/test/device/host/deployment/security-proof claim without exact evidence.

## Unit 97 evidence

- Checker requires the inventory renderer to replace stale children before rendering either state; empty placeholder and populated rows are explicit list items; row filename and exact size remain exposed text; list heading remains visible; and Clear disabled state derives from the final inventory after either branch.
- Six mutation regressions reject stale children, hidden/semantically incorrect empty and populated items, missing size text, incorrect Clear disabled state and loss of the visible list heading.
- Test method count: 117 (static count only). Checker/tests NOT RUN. Browser/keyboard/screen-reader/device/CI NOT RUN.
- Implementation commit: 43e721326a61195fef6390f3ec673101eba8f6bb. Next Unit 98 as above.


## Unit 98 evidence

- Checker requires exactly one clearButton.disabled assignment, inside renderFiles, derived from selected.length === 0 after either list branch. Direct writes from handlers or derivation from incoming/candidate data are rejected.
- Accepted append/repeat feedback reports both the batch delta and resulting combined inventory count. Empty, rejection and cancellation feedback read the unchanged count from the preserved selected inventory; no rejected candidate count or hardcoded count may substitute.
- Clear transition remains: empty inventory → reset picker → focus enabled picker → render empty list and disabled Clear → announce zero remaining.
- Six mutation regressions added. Test method count: 123 by static count only. Checker/tests/browser/keyboard/screen-reader/device/CI NOT RUN.
- Source implementation unchanged; checker/test commit records Unit 98. Next Unit 99 as above.
