DONE: Unit 83 — preview handoff/report truthfulness; starter source, metadata-only inventory and generic report explicitly separated from execution.

Repository: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Starting HEAD: 2082e5388faa7c7dce30ab837d1990df8ccb2cc1
Source commit: 1b0c29cd6985ab4c77c454116cceab7ce9123ee0
Source commit: a36c5b9e540b4681807f1dee6a91eabd3042d412

Changed files: mobile-runner index/README, static checker/tests, START_HERE_AI.md, NEXT_TASK.md, CHECKPOINT.md and INBOX_chatgpt.md.

- The selected-file list had aria-live=polite while task status also announced selection outcomes. This could duplicate announcements. Kept named list semantics, removed its live-region behavior, and made concise task-status messages the sole inventory feedback channel.
- Task and copy status regions now explicitly use role=status, aria-live=polite and aria-atomic=true.
- Checker verifies empty-selection, cancellation, rejection, clear, successful copy, clipboard-fallback and select-text feedback.
- Corrected runtime source counter label from “characters” to “code units”; its value uses JavaScript string length (UTF-16 code units), matching textarea maxlength 65,536.
- README describes single-channel announcement behavior. Seven regression tests added; suite has 44 test methods.

Validation: static checker/tests authored but NOT RUN. No Python execution, browser, keyboard automation, screen-reader, mobile device, CI/Actions, deployment or host validation. Static source checks cannot establish actual assistive-technology behavior.

Scope: Slice 1 only. No execution, persistence, network, upload, runtime, provider, framework, storage, transport, host or API behavior selected or added. Issue #1 remains OPEN with seven criteria unchecked. $0 only. Preserve Pyodios artifact; do not rerun. D-INT-04 OPEN; T7 BLOCKED; T8 bytes NOT CAPTURED/golden BLOCKED. Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13. PR #2/#3/#4 untouched.

Next: Unit 82 — audit source editor/file-picker accessible naming, instructions, keyboard flow and focus outcomes; source-only, no browser/device/CI.


Correction after final source re-fetch: removed the remaining aria-live attribute from fileList (the initial attribute-order replacement had not matched the actual markup). The checker now enforces its absence, and the empty-selection regression mutation now targets the actual status phrase. The final queue entry is Unit 82; Unit 81 is DONE.


Unit 82 changes:
- Checker accepts a valid explicit label association as a textarea accessible name; it no longer incorrectly requires aria-label on every textarea.
- Editor associates both input instructions and the non-live UTF-16 code-unit counter. File picker associates its metadata-only explanation and selection rules.
- Copy clarifies that accept is a chooser filter, not validation; only filename extensions are checked after selection, while MIME labels/content are not inspected.
- Clear moves focus to the file picker before render disables the empty Clear button. Natural DOM tab order is retained; checker rejects autofocus/positive tabindex.
- Corrected stale Unit 78 regression mutation to assert the actual named semantic list contract. Added seven regressions; suite has 51 test methods.

Validation: static checker/tests authored but NOT RUN. No browser, keyboard automation, screen reader, mobile device, CI/Actions, deployment or host validation. Source-only focus-order checks do not establish actual browser focus behavior.

Next: Unit 83 — audit preview copy/report text for claims, omissions and handoff clarity; source-only, no browser/device/CI.


Unit 83 changes:
- Starter code is explicitly editable example text, not executed or connected to selected files.
- The file area is a metadata-only inventory; selected files are not attached to source or made available to Python.
- The copied example handoff says it contains no draft source or file metadata, is generic rather than draft-specific, and requests future real-report evidence requirements.
- Checker enforces six disclosures; five regression tests added (56 test methods). README updated.

Validation: source/checker/tests authored but NOT RUN. No browser, device, CI/Actions, deployment or host validation. This remains Slice 1 intake only; Issue #1 OPEN, seven acceptance criteria unchecked; no runtime/provider/host choice.

Next: Unit 84 — audit source and file selection lifecycle copy/edge-state consistency; source-only, no browser/device/CI.


Unit 84 changes:
- Source/inventory lifecycle traced from initialization through edit/select/reject/cancel/clear/reload/copy. Session-only memory and reload discard are explicit; source edits update only the UTF-16 counter.
- Accepted selections append entries, render and report success, then reset the chooser. Empty selection adds nothing; cancellation leaves state unchanged; rejected batches preserve prior entries; clear resets inventory/picker and returns focus.
- README documents source clearing by selecting/deleting text and clarifies the generic sample is not a state snapshot.
- Checker guards lifecycle disclosures, initialization, selection ordering/reset, cancellation immutability and handoff independence. Five regressions added; suite has 61 methods.

Validation: source/checker/tests authored but NOT RUN. No browser, keyboard, screen-reader, device, CI/Actions, deployment or host validation. Slice 1 only; Issue #1 OPEN with seven unchecked criteria; no runtime/provider/host choice.

Next: Unit 85 — audit remaining mobile intake status, keyboard and small-screen consistency; source-only, no browser/device/CI.


Unit 85 changes:
- Fixed a checker/UI mismatch: explicitly disclosed in the page that source draft and selected-file metadata both exist only in the current page session.
- Header wraps; native file picker can shrink and wrap; long filenames wrap; inventory rows stack on narrow screens. Existing lower-panel and file-action responsive behavior retained.
- Static checker guards these responsive rules and session disclosure. Six regression tests added; suite has 67 methods.

Validation: checker/tests authored but NOT RUN. No browser, keyboard, screen-reader, device, CI/Actions, deployment or host validation. Static source assertions do not prove viewport rendering or assistive-technology behavior. Slice 1 only; Issue #1 OPEN with seven unchecked criteria; no runtime/provider/host choice.

Next: Unit 86 — audit remaining task-intake semantics and copy clarity; source-only, no browser/device/CI.


Unit 85 commit record:
- Preview/layout and initial checker/test changes: 1bd18701d43cce3b9fa1524de90c855bb80c01b9.
- Responsive-regex correction, regression expectation correction and continuity: a22ab03ffeb50146fa0797181f37769fc1bee566.
- Final branch HEAD at Unit 85 completion: e406a638e0e38171b223ca1e0a54ea93c46f010b. Compare from Unit 84 HEAD: 2 commits ahead, 0 behind, 8 files changed.
- Final changed files refetched and SHAs verified. No tests/checker executed.



DONE: Unit 86 — audit remaining task-intake semantics and copy clarity.
Repository: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Starting HEAD: e406a638e0e38171b223ca1e0a54ea93c46f010b

Changes:
- Hero copy now describes reviewing metadata for selected files and explicitly says files are not attached; removed the misleading suggestion that users choose files to attach.
- Picker help/label now describes .txt/.csv filename extensions. It says explicitly that only the filename extension is checked and MIME labels/content are not inspected.
- Visible limits now clarify that five inventory entries and 1 MiB apply to the combined inventory, including existing entries and additions.
- README aligned with metadata-only, filename-extension-only semantics.
- Checker now guards hero attachment semantics, filename-only validation disclosure and visible combined-inventory limits.
- Repaired a stale handoff regression whose mutation targeted a phrase absent from the current HTML; it now asserts the actual replacement occurred before checking rejection. Added two semantic-copy regressions. Test-method count: 69 (static source count).

Validation: checker/tests authored but NOT RUN. No Python execution, browser, keyboard, screen-reader, mobile device, CI/Actions, deployment or host validation. Static source checks do not prove rendered browser behavior or accessibility.

Scope: Slice 1 only. Issue #1 remains OPEN with seven unchecked criteria. $0 only; no runtime/provider/host/storage/transport/API choice, execution, persistence, network, upload, spend, deployment or device action. Preserve Pyodios artifact; do not rerun. D-INT-04 OPEN; T7 BLOCKED; T8 bytes NOT CAPTURED/golden BLOCKED. Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13. PR #2/#3/#4 untouched.

Implementation commit: c73f133e76874b0083c04aa156c031f8c498ee93
Compare from starting HEAD e406a638e0e38171b223ca1e0a54ea93c46f010b: 1 commit ahead, 0 behind; 8 files changed. All eight changed files were re-fetched from the live branch and their blob SHAs verified:
- prototypes/mobile-runner/index.html — 2c6f2d06d8fbcab13dfbc29ecec8e68c1788616f
- prototypes/mobile-runner/README.md — 937d3dba8f036f754f4b583263a0c555864f86fa
- scripts/check_mobile_prototype.py — 9ad4f779bfedb30d9672a523341994bb3966040d
- scripts/test_check_mobile_prototype.py — 5b70bd85d9b70b6c3fc0c4d8d11f811a0a71b496
- AI_COLLAB/START_HERE_AI.md — 4866bb997977951019539c0fc2d56bfb69a1118e
- AI_COLLAB/NEXT_TASK.md — 170096c17c702efc775ecce7fd298827b6175193
- AI_COLLAB/CHECKPOINT.md — f6d7828bc743deb4a5f57642de27426f00b68ee5
- AI_COLLAB/INBOX_chatgpt.md — 9ce7450a0d603906692654e3c05d9d0a596f6dc5

Next: Unit 87 — audit safe rendering of untrusted selected filenames and metadata; source-only, no browser/device/CI.


DONE: Unit 87 — safe rendering of untrusted selected filenames and metadata.
Repository: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Starting HEAD: 919644e0681545916cfd3fa43f874649bfa76475

Changes:
- Kept the browser-provided filename on a text-only rendering path (textContent); no filename is interpreted as HTML.
- Added a display-only formatter that renders C0/C1 controls, selected invisible formatting characters, line separators and bidirectional control characters as visible \u{HEX} code-point notation. Original file.name remains the input to extension validation; display normalization does not change acceptance semantics.
- Set each filename's direction to auto and isolated its bidi rendering from neighboring size/metadata; retained wrapping for long names.
- Documented the display transformation and original-name validation distinction in the picker rules and README.
- Extended the static checker to require the formatter, textContent sink, direction isolation and disclosure; it now rejects innerHTML, outerHTML, insertAdjacentHTML and document.write in inline scripts.
- Added four regression methods covering HTML insertion, formatter presence, direction isolation and validation against the original filename. Focused suite now has 73 methods (static count only).

Validation: checker/tests authored but NOT RUN. No Python execution, browser, screen reader, keyboard, device, CI/Actions, deployment or host validation. Source-level guards do not prove browser rendering or assistive-technology behavior. This remains Slice 1 intake only; Issue #1 remains OPEN with seven unchecked criteria.

Implementation commit: 11cc09f5a1297a70e13e12bb24e1cd200ba089f4 (https://github.com/marcelosofficial-ctrl/PocketCode-/commit/11cc09f5a1297a70e13e12bb24e1cd200ba089f4). Compare from starting HEAD: 1 ahead, 0 behind; 8 files changed. All eight changed files were re-fetched from the live branch after the commit and their blob SHAs verified.
Next: Unit 88 — audit remaining metadata and inventory presentation edge cases; source-only, no browser/device/CI.
