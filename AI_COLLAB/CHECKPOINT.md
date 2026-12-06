DONE: Unit 82 — editor and picker accessible names, instructions and focus outcomes.

Repository: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Starting HEAD: 231af9f796c01f5fbe582f526d7890443792ae2b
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
