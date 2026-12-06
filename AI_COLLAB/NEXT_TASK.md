# NEXT TASK — PocketCode

Updated 2026-12-06. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`. Fetch live HEAD before work.

## Current state

Units 90–107 are DONE; see START_HERE_AI.md and CHECKPOINT.md for queue and commit pins. Unit 107 tightened projection provenance: renderer is limited to committed selected entries; displayed counts are selected.length except accepted batch delta additions.length. Eight mutation regressions; 193 main + 12 handoff = 205 methods by static count only. Checker/tests/browser/keyboard/screen-reader/device/CI NOT RUN; HTML unchanged. Unit 108 next: cross-handler event lifecycle and picker reset/reselection semantics.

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

T7/T8 source and evidence reconciliation is recorded in INDEX and historical checkpoints. D-INT-04 remains open; T7 BLOCKED; T8 bytes NOT CAPTURED and golden acceptance BLOCKED. No runtime/host choice inferred.

## Durable gates and safety boundaries

- Issue #1 OPEN: “MVP gate: prove a safe Python run-and-inspect workflow”; all seven acceptance criteria unchecked. This preview does not establish an executable PocketCode host/runtime adapter.
- $0 only. No paid accounts, trials, billing, provider workloads, public execution endpoint or spend.
- Preserve the Pyodios artifact; do not rerun. Native comparator and actual PocketCode host remain unestablished.
- D-INT-04 OPEN; T7 BLOCKED; T8 rendered bytes NOT CAPTURED/golden acceptance BLOCKED.
- Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13 exactly. PR #2/#3/#4 remain untouched.
- Static source assertions are not browser, runtime, accessibility or security proof. No CI/test/device/host/deployment/security-proof claim without exact evidence.

## Units 97–98 evidence summary

- Inventory rendering replaces stale children and exposes empty/populated rows as named list items with sanitized filenames and exact byte sizes. Clear disabled state derives only from committed inventory.
- Accepted feedback reports batch delta and resulting count; empty/rejected/cancelled outcomes report unchanged count; Clear renders zero before announcing. Six regressions per unit; counts are static only. Checker/tests/browser/device/CI NOT RUN. See START_HERE and CHECKPOINT for commit history.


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


## Unit 104 summary

- Draft/counter isolation remained intact: only the counter reads editor length and updates its own display; the 65,536 UTF-16 code-unit boundary is preserved. See START_HERE and CHECKPOINT for regression and commit pins. Tests NOT RUN.


## Unit 105 evidence

- HTML unchanged. Checker isolates file-selection, inventory-render, Clear, rejection and cancellation scopes from the editable draft and generic sample, including direct DOM lookups and recognized editor/sample aliases.
- File objects are restricted to original `name` and exact `size` metadata. MIME-property inspection is rejected for direct File references, indexed incoming/inventory entries and recognized local file aliases. Existing global guards continue to reject FileReader, text/arrayBuffer/stream reads, network/upload paths and browser persistence. Page-session disclosure and selection bounds/atomicity/reselection behavior remain.
- Ten mutation regressions added. Main test module: 170 methods; handoff module: 12; combined 182 by static count only. Checker/tests/browser/keyboard/screen-reader/device/CI NOT RUN.
- Source/test commits: 95ecc4df0cbd74f3a4f80f774c8612e851f6600e, bf899c3eb5a6c400db98ac74414611aef9098501 and 179dd4de0d3b29c068ef5e714c3cd44cf10259d3. Next Unit 107: audit status and inventory projection provenance under malformed or reordered transitions.


## Unit 106 evidence

- The selected array remains the sole page-session inventory authority. Checker now requires exactly two mutation operations: the validated picker handler replaces the committed array with its candidate snapshot, and Clear empties it. No other handler may mutate inventory.
- Renderer, rejection and cancellation are read-only with respect to inventory. Checker rejects direct mutator calls outside the two authorized handlers, indexed/length writes, selected-array reassignment (while allowing its one declaration), writable local aliases, and escapes through global/document state, Object/Reflect mutation, unknown function arguments, or return/yield.
- Candidate inventory must be copied from committed entries plus the explicit incoming picker batch before validation; existing count/extension/per-file/aggregate validation order and post-commit render/feedback ordering remain required.
- Fifteen mutation regressions added. Main test module: 185 methods; handoff module: 12; combined 197 by static count only. Checker/tests/browser/keyboard/screen-reader/device/CI NOT RUN. HTML unchanged.
- Source/test commits: 28bcf6225f39e11188f3fbbfe2b57f412024e927 and 5fabd602e549f060154edec52e9b883583c713e1. Next Unit 107: audit status and inventory projection provenance under malformed or reordered transitions.


## Unit 107 evidence

- Renderer is explicitly forbidden from referencing incoming/additions/candidates; it renders committed selected entries only. All five count projections are constrained: four current-state counts from selected.length and one accepted batch delta from additions.length.
- Eight mutation regressions cover candidate/incoming renderer sources, mixed projections, extra/literal/cached counts, incorrect accepted delta, premature Clear feedback, candidate rejection counts and stale cancellation counts.
- Main test module: 193 methods; handoff module: 12; combined 205 by static count only. Checker/tests/browser/keyboard/screen-reader/device/CI NOT RUN; HTML unchanged.
- Checker/test commits and continuity SHAs are pinned in the latest checkpoint. Next Unit 108: cross-handler event lifecycle and picker reset/reselection semantics.
