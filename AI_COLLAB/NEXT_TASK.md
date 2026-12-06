# NEXT TASK — PocketCode

Updated 2026-12-06. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`. Fetch live HEAD before work.

## Current state

Units 90–103 are DONE; see START_HERE_AI.md and CHECKPOINT.md for full sequence and commit pins. Unit 101: Audited repeated copy/select actions and fixed stale asynchronous clipboard completions. Each copy starts a shared monotonic action sequence and announces a pending state before clipboard work; success/failure results are ignored if a newer action superseded them. Select invalidates pending copy work before focus/selection, so stale failures cannot steal focus or overwrite newer status. Eleven mutation regressions added (150 test methods by static count). Checker/tests/browser/keyboard/screen-reader/device/CI NOT RUN. Unit 102 DONE: added scripts/check_sample_handoff.py and scripts/test_check_sample_handoff.py. The checker pins the exact static generic sample, constrains clipboard payload to sample.value, confines sample references to Copy/Select handlers, rejects draft/file/status reads, rejects sample mutation and submit/dispatch side effects. Nine mutation regressions; 159 test methods by static count only. NOT RUN: checker/tests/browser/device/CI. Sample HTML unchanged. Implementation commit: 9ad81ee668e563d7bb94ce8e36c2d3e6395d4bd0. Continuity formatting follow-up: 947874c616a7364fedab0d79189294706d6be48f. Unit 103 DONE: repaired malformed regex quoting in scripts/check_sample_handoff.py and hardened global immutability checks for direct DOM lookup plus Copy/Select handlers. Added three mutation regressions, including local-alias mutation; 162 test methods by static count only. Checker/tests/browser/device/CI NOT RUN; HTML unchanged. Source/test commits 70f70d997ad60406e6b7b8f3cfc5835a31afbfaa, c440bad0e221dcf361248511b5076ad57161c7b6 and e34d1454b29b4e980df5d9061fd48f8db82790da. Next Unit 104: audit draft editor/source-counter provenance and session lifecycle; edits must affect only draft/counter, never sample or selected-file inventory, while preserving the 65,536 UTF-16 code-unit boundary.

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


## Unit 99 evidence

- Source audit confirmed the editor label plus sourceHelp/sourceCount descriptions; picker label plus filePickerHelp/fileRules descriptions; inventory role=list named by its visible filesHeading; and Run's runExplanation description.
- Static checker now walks all static aria-labelledby/aria-describedby IDREFs and rejects unresolved targets, hidden/inert/aria-hidden targets, empty target text, and targets hidden by ID-based display:none rules. It also rejects associated labels with empty visible text.
- Clear must retain visible button text and native disabled state; aria-disabled is rejected as a substitute for the native disabled attribute.
- Six mutation regressions cover unresolved references, hidden targets, empty naming target, responsive CSS hiding, Clear native/visible state and empty associated labels.
- Test method count: 129 (static count only). Checker/tests NOT RUN. Browser/keyboard/screen-reader/device/CI NOT RUN. HTML unchanged.
- Next Unit 100: audit sample handoff name/readonly semantics, copy/select action names and copy-status relationship across clipboard success/fallback; source-only.


## Unit 100 evidence

- The sample report textarea retains a meaningful accessible name and native `readonly`; `aria-readonly` is not accepted as a substitute.
- Copy and Select text buttons retain visible names that are not overridden by ARIA naming attributes.
- Copy feedback stays in its own polite, atomic `copyStatus` region; success, clipboard fallback and manual select each write exactly once there and never to task `status`.
- Success is announced only after `await navigator.clipboard.writeText(sample.value)` resolves. Failure focuses/selects the sample and explicitly says manual copying is available; Select text does not claim clipboard success.
- Ten mutation regressions added. Test method count: 139 (static count only). Checker/tests/browser/keyboard/screen-reader/device/CI NOT RUN. HTML unchanged.
- Next Unit 101: audit sample handoff copy/select focus and status reset/ordering across repeated actions; source-only.


## Unit 101 evidence

- A single initialized monotonic sequence orders copy/select actions. Each copy captures a new sequence and announces a pending state before clipboard access.
- Clipboard success and fallback are ignored if a newer action has superseded the request. A stale failure cannot focus/select the sample or replace newer feedback.
- Select text invalidates pending clipboard work before focusing/selecting, then reports its own outcome. Only the newest action can publish terminal copy feedback.
- Eleven mutation regressions added. Test method count: 150 (static count only). Checker/tests/browser/keyboard/screen-reader/device/CI NOT RUN. Sample handoff HTML changed; task intake and execution boundaries unchanged.
- Next Unit 102: audit sample handoff action data provenance and immutability: copy/select must use only the fixed generic sample, never draft or file metadata; source-only.


## Unit 103 evidence

- Fresh source audit found the Unit 102 checker had a malformed quoted raw-regex literal in its final dynamic-assignment guard. The checker module therefore could not be imported, so the Unit 102 regression module would fail during collection; this defect had not been runtime-tested.
- Repaired the expression using a triple-quoted raw regex and factored the direct sample-element locator into a reusable regex. The global immutability guard now detects assignments through either the local `sample` reference or a direct `getElementById("sampleReport")` expression; sample references are removed by regex before checking for unexpected references.
- Added three mutation regressions: direct DOM-lookup assignment from the editor, sample-content mutation inside Select, and mutation through a local alias of the sample textarea. Existing nine provenance regressions retained.
- Test method count: 162 by static count only. Checker/tests/browser/keyboard/screen-reader/device/CI NOT RUN. Sample HTML unchanged.
- Source/test commits: 70f70d997ad60406e6b7b8f3cfc5835a31afbfaa and c440bad0e221dcf361248511b5076ad57161c7b6. Next Unit 104: audit draft editor and source-counter provenance/session lifecycle, ensuring edits affect only draft/counter and do not alter sample or selected-file inventory; retain the 65,536 UTF-16 code-unit boundary.
