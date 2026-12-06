# NEXT TASK — PocketCode

Updated 2026-12-06. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`. Fetch live HEAD before work.

## Continuity summary — Units 53–72

The T7/T8 pass reconciled manifest→receipt→report propagation, publication payload identity, report acknowledgement, historical versus active format-1 source, digest validation claims, golden-byte wording and owner-decision dependencies. Active formatter adds `Request manifest:` under format 1; this is source evidence, not owner approval or captured output. D-INT-04 asks separately for exact baseline/output target, format-version policy and bounded golden-byte capture permission. T7 BLOCKED; T8 bytes NOT CAPTURED/golden BLOCKED. No code/tests changed or run. Issue #1 OPEN.

## Completed — Unit 73: first product slice plan

At starting HEAD `4714820a`, rechecked Issue #1, first-run workflow, $0 rules, security, execution acceptance, host audit, gate map and prototype. Recommended ending broad research and building a dependency-free mobile task-intake UI: editable explicit-paste source, selected-file review, disabled Run boundary, visibly simulated examples and selectable/copyable sample report. No runtime, host, framework, storage, API or provider selected. Not a real runner; Issue #1 remains open. Added `ISSUE1_FIRST_PRODUCT_SLICE_PLAN_20261206.md`. No code/tests changed or run; bounded source/test approval remains required.

## Completed — Unit 74: implementation preflight and approval-boundary refresh

Refetched startup files, live branch, latest five commits, Issue #1 and comments. HEAD at start: `a37c438e1475501d3785706924ea88cfcad3fa26`; no newer commits; Issue #1 OPEN, seven criteria unchecked, no comments. Inspected prototype HTML, README, checker/tests and workflows. Slice 1 can stay within documented static files. No Actions run or deployment triggered.

## Completed — Unit 75: owner-approved Slice 1 mobile task intake

Owner explicitly approved bounded source/test edits. Replaced fixed-fixture simulation with dependency-free phone-first intake. Editable source (65,536-character cap); user-selected .txt/.csv files inventoried by filename and size only (256 KiB/file, five files, 1 MiB total). Run disabled and execution unavailable. Illustrative handoff is not tied to draft and has selectable/copyable fallback.

No Python execution, file-content reads, uploads, network, persistence, job/execution IDs, artifacts, runtime/provider/framework/API/storage/host selection, deployment, Actions run, device action, account or spend. Static checker/tests authored, NOT RUN. Browser, mobile and assistive-technology validation NOT RUN. Issue #1 remains OPEN with seven criteria unchecked; Slice 1 is not Issue #1 acceptance.

## Completed — Unit 76: Slice 1 source review and bounded corrections

Reviewed HTML, README, checker and tests. Fixed MIME-independent extension checks, metadata-collision deduplication and sample handoff provenance; added four regression cases. Static checker/tests NOT RUN. No browser, assistive-tech, device, Python, Actions or deployment validation.

## Completed — Unit 77: static file-selection edge-case coverage

Centralized rejection resets picker and preserves prior inventory. Inventory mutates only after count, extension, per-file and aggregate validation. Re-selection adds a disclosed distinct entry; clear resets inventory and picker. Exact 256 KiB/file and 1 MiB aggregate boundaries are inclusive. Added seven static regressions (20 total). Checker/tests NOT RUN; no browser/device/assistive-tech/Actions/deployment validation.

## Completed — Unit 78: source-level usability and accessibility review

Reviewed keyboard order, live feedback, inventory semantics and narrow-screen CSS. Removed the editor's per-keystroke writes to the shared live status region; the character counter still updates. Added source-editor instructions, a named polite list with list-item semantics for empty/populated inventory, and four static regression cases for live-region noise, list semantics, source instructions and narrow layout. Checker now guards focus indicators, status regions and responsive rules; test fixture now includes the source limit constants and extension allowlist. README documents announcement behavior.

Changed prototype HTML/README, static checker and focused tests. Checker/tests authored, NOT RUN. No browser, keyboard/assistive-tech, mobile device, Python, CI, Actions or deployment validation. Issue #1 remains OPEN; seven criteria unchecked. Slice 1 remains intake-only.

## Completed — Unit 79: static-checker blind spots and fixture fidelity

The 24-test synthetic HTML fixture did not match the live prototype; several mutations targeted markup that was absent. Replaced it with a fixture read directly from `prototypes/mobile-runner/index.html` and corrected mutations to match actual labels, disabled Run markup, source listener and extension regex.

Strengthened `scripts/check_mobile_prototype.py` to require actual five-file-count enforcement, referenced help/heading IDs, picker and Run descriptions, read-only illustrative report, and no inline Run reference. Added rejection checks for script `src`, linked assets, dynamic imports/script creation, clipboard reads and drop listeners. README now states the checker is source-text regression coverage, not a security boundary.

Eight focused regressions added; suite now has 32 test methods. Static checker/tests NOT RUN. No Python, browser, device, assistive-tech, CI/Actions or deployment validation. This is not a security proof and Issue #1 remains OPEN with seven unchecked criteria.

Source commits: `b3282b1f3412aad07e5c2f4606fbe758379387c0`, `ff45361107b98caf1656a74caf279d3a23154234`, `0f08943af6d0a243d3bd0465e61ba6f4499ff25b`, `918e694fafa16c75ab172ed1bf263613713843af`, `29950fb94290b8c7c3355f20ef11f33446373bd4`.

## Next unit — Unit 80: audit file-selection state and source/copy edge cases from the real page; source-only, no browser/device/CI.

## Durable gates

- Issue #1 OPEN; seven acceptance criteria unchecked. No executable PocketCode host/runtime adapter in audited branch.
- $0 only; no paid accounts, trials, billing, provider workloads or public execution endpoint.
- Preserve Pyodios artifact; do not rerun. Native comparator and actual PocketCode host remain unestablished.
- D-INT-04 OPEN; T7 BLOCKED; T8 rendered bytes NOT CAPTURED/golden BLOCKED.
- Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13. PR #2/#3/#4 untouched.
- No tests, CI, device, host or deployment claims without exact evidence.


## Completed — Unit 80: file-selection state and source/copy edge cases

Chooser cancellation reports cancellation without changing inventory. Zero-byte .txt/.csv files remain valid metadata entries; upper size bounds remain inclusive. Source wording/counter match the 65,536 UTF-16 code-unit textarea maxlength (some emoji count as two). Static checks guard cancellation, zero-byte policy, source-limit wording, clipboard completion before success feedback, and focus/select fallback. Five regression tests added (37 methods total; source commit `9326fbab`). README updated. Tests NOT RUN; no browser, device, CI, Actions or deployment validation.

## Next — Unit 81

Audit accessible status announcements for chooser cancellation/rejection, empty selection, clear and copy fallback. Source-only; no browser/device/CI.


## Completed — Unit 81: accessible status announcement audit

The inventory list previously had its own polite live region while selection also updated task status, risking duplicate announcements. Kept its named list semantics but removed live-region behavior; concise task-status messages are now the single feedback channel for inventory changes. Task and copy status regions explicitly use polite, atomic status semantics. Audited empty selection, cancellation, rejection, clear, successful copy, clipboard fallback and select-text feedback. Corrected the live source counter runtime string from “characters” to “code units” so it matches UTF-16 maxlength semantics. Checker now guards these contracts; seven regressions added (44 test methods). README updated. Tests/checker NOT RUN; no browser, screen reader, device, CI, Actions or deployment validation.

## Next — Unit 82

Audit source editor and file-picker accessible naming, instructions and keyboard flow for label/help associations and focus outcomes; source-only, no browser/device/CI.


## Completed — Unit 82: editor and picker accessible names, instructions and focus

The source editor uses its explicit associated label as its accessible name; checker now accepts either a non-empty aria-label or a matching label-for association instead of incorrectly requiring aria-label on every textarea. Editor help and the non-live source counter are both associated with the editor. File picker help now explicitly explains metadata-only handling and is associated together with the format/size rules. Wording distinguishes the chooser accept filter from post-selection filename-extension validation; MIME labels/content are not inspected. Clear-selection returns focus to the file picker before the now-empty Clear control is disabled. Natural DOM order remains in place; checker rejects autofocus/positive tabindex. Corrected a stale Unit 78 test mutation to match the current non-live inventory list. Seven new regressions; suite has 51 test methods. Static checker/tests NOT RUN; no browser, keyboard, screen-reader, device, CI, Actions or deployment validation.

## Next — Unit 83

Audit preview copy/report text for claims, omissions and handoff clarity; source-only, no browser/device/CI.


## Completed — Unit 83: preview handoff and report truthfulness

Made the prefilled Python visibly an editable example only, not executed or connected to selected files. Renamed the file area as a metadata-only inventory and explicitly says selected files are neither attached to source nor available to Python. The copied sample now says it contains no source or selected-file metadata from the draft, identifies itself as generic, and asks for future real-report evidence requirements rather than task-specific review. Static checker enforces these six disclosure statements; five regression tests added, bringing the suite to 56 methods. README boundaries updated. Checker/tests NOT RUN; no browser/device/CI/Actions validation.

## Completed — Unit 84: source and file-selection lifecycle consistency

Audited initial source/inventory state, source edits and counter initialization, accepted/empty/rejected selections, chooser cancellation, clear/focus, reload and generic handoff independence. Source and inventory are page-session memory only; edits update the counter without task-status changes, accepted selections append then reset the chooser, cancellation leaves inventory untouched, rejection preserves prior entries, and reload discards both. README documents the lifecycle and lack of a source-clear control. Static checker guards disclosures, initialization, chooser reset, cancellation immutability and handoff independence. Five regression tests added; suite has 61 methods. Tests/checker NOT RUN; no browser, keyboard, screen-reader, device, CI/Actions, deployment or host validation.

## Next — Unit 85

Audit remaining mobile intake status, keyboard and small-screen consistency; source-only, no browser/device/CI.
