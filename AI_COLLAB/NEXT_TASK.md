# NEXT TASK — PocketCode

Updated 2026-12-06. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`. Fetch live HEAD before work.

## Current state

Unit 90 is DONE. Rejection precedence is deterministic: combined entry count, incoming filename extension, incoming per-file size, then aggregate size over existing plus incoming entries. Unit 91 is DONE: accepted status distinguishes batch additions from resulting combined-inventory count; empty, rejected and cancelled outcomes report unchanged count; clear reports zero remaining. Unit 92 is DONE: repaired checker fidelity by removing an obsolete cancellation-copy assertion, extracting selection-handler source before its first use, and requiring each rendered row to display its own exact File.size; added one regression (92 methods, static count only). Checker/tests NOT RUN. Unit 93 is DONE: empty change is a true no-op and accepted re-selections append distinct entries. Unit 94 is DONE: accepted, rejected, empty, cancelled and cleared paths now have explicit picker-reset order checks; cancellation resets before feedback while preserving inventory; four lifecycle mutation regressions added (100 methods, static count only). Checker/tests NOT RUN. Unit 95 is DONE: selection/rejection/cancellation handlers do not force focus changes; Clear empties, resets, focuses the enabled picker exactly once, then rerenders/disables Clear. Checker rejects focus-stealing handlers and tabindex/autofocus overrides; five mutation regressions (105 methods, static count only); NOT RUN. Native chooser focus restoration remains unverified without browser/device testing. Next: Unit 96 — audit selection status announcements and focus behavior with live-region semantics; source-only, no browser/device/CI. Slice 1 remains intake-only.

## Continuity: earlier architecture and evidence (Units 53–72)

The T7/T8 pass reconciled manifest→receipt→report propagation, publication payload identity, report acknowledgement, historical versus active format-1 source, digest-validation claims, golden-byte wording and owner-decision dependencies. The active formatter's `Request manifest:` addition is source evidence only. D-INT-04 still requires separate owner decisions on exact baseline/output target, format-version policy and bounded golden-byte capture. T7 BLOCKED; T8 rendered bytes NOT CAPTURED/golden BLOCKED. No architecture, runtime or host decision was inferred.

## Slice 1 — approved scope and current behavior

The owner explicitly approved bounded source/test changes for a dependency-free, static, phone-first task-intake preview. It provides:
- An editable Python source draft, prefilled with illustrative starter code only; 65,536 UTF-16 code-unit limit.
- Explicit user-selected files whose names end in `.txt` or `.csv`; filename extensions only are checked. MIME labels and contents are not inspected or read.
- Metadata-only inventory: filename and byte size. Files are not attached to the source or available to Python.
- Limits across the combined inventory: five entries, 256 KiB per file and 1 MiB total. Re-selecting a file intentionally adds another entry.
- A permanently disabled Run action and a fixed, generic, selectable/copyable example handoff unrelated to the current draft.
- Source and selected-file metadata in page memory only; reload/leave discards them.

No Python execution, file-content reads, upload, network, persistence, fake IDs/results/artifacts, runtime/provider/framework/API/storage/transport/host choice, deployment, Actions run, spend or device action is part of Slice 1. Later slices require separate owner decisions.

## Completed Slice 1 units

- 73–75: planned and preflighted intake, then owner approved bounded Slice 1 implementation.
- 76–79: corrected extension-only handling and file identity behavior; made rejection atomic; added limit/selection edges; improved keyboard/accessibility/live status; aligned static checker with the real HTML fixture and added source-level safety guards.
- 80–82: audited cancellation, zero-byte files, UTF-16 semantics, clipboard fallback, announcement behavior, editor/picker labels and help, chooser-filter wording and focus outcomes.
- 83–85: clarified starter code versus execution, metadata-only files versus executable inputs, generic handoff independence, session lifecycle and reload discard; added small-screen wrapping and session-only disclosure.
- 86: removed an attachment implication from the hero; made picker wording explicitly filename-extension-only and clear that MIME/content are not inspected; made combined inventory limits explicit; repaired a stale regression mutation so it targets the current handoff disclosure; added two copy-semantics regressions. Total focused test methods: 69 (static count only).
- 87: kept selected filenames on a textContent-only rendering path; escaped C0/C1 controls, selected invisible characters and bidi formatting controls as visible code-point notation; isolated filename direction with dir=auto and CSS unicode-bidi:isolate; extension checks continue to use the original browser filename. Checker forbids HTML injection sinks and guards formatter/disclosure; four regression tests added (73 methods, static count only).

Unit 87 and Unit 88 source/checker/test and continuity commit SHAs are in CHECKPOINT.md. Static checker/tests remain NOT RUN; there has been no browser, keyboard, screen-reader, device, CI/Actions, deployment, Python or host validation.

## Completed unit — Unit 94

Audited accepted, rejected, empty, cancelled and cleared chooser transitions. Accepted selection renders and reports the appended batch before resetting; rejected selection resets before unchanged-inventory feedback and remains mutation-free; empty change reports, resets and returns before candidate construction/mutation/render; cancellation resets before reporting and remains inventory/render mutation-free; clear empties, resets, focuses the picker, renders empty state and reports zero. Explicit re-selection remains a distinct append. Four regression mutations cover cancellation reset absence/order and rejection reset absence/order (100 methods, static count only). Checker/tests NOT RUN.

## Next unit — Unit 95

Audit chooser focus restoration and keyboard continuity across accepted, rejected, cancelled and clear paths. Ensure no path leaves focus on a removed/disabled control, avoid unexpected focus movement after ordinary selection/rejection/cancellation, and retain the existing clear-to-picker focus behavior. Source-only, no browser/device/CI execution.

## Durable gates and safety boundaries

- Issue #1 OPEN: “MVP gate: prove a safe Python run-and-inspect workflow”; all seven acceptance criteria remain unchecked. No executable PocketCode host/runtime adapter is established by this preview.
- $0 only. No paid accounts, trials, billing, provider workloads, public execution endpoint, or spend.
- Preserve the Pyodios artifact; do not rerun. Native comparator and actual PocketCode host remain unestablished.
- D-INT-04 OPEN; T7 BLOCKED; T8 rendered bytes NOT CAPTURED/golden acceptance BLOCKED.
- Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13 exactly. PR #2/#3/#4 remain untouched.
- No CI, test, device, host, deployment or security-proof claim without exact evidence. Static source assertions are not browser, runtime, accessibility or security proof.


## Completed unit — Unit 95

Audited keyboard focus continuity. Accepted/empty selection, rejection and cancellation paths do not call focus/blur on the picker, editor or Clear control; they rely on native chooser focus return, which is not verified by static inspection. Clear empties inventory, resets picker value, focuses the enabled picker exactly once, then rerenders and disables Clear. Checker rejects focus-stealing handlers and all autofocus/tabindex overrides, preserving natural DOM order. Six mutation regressions added: focus-steal in selection, rejection, cancellation, Clear focus after rerender, and negative tabindex override; unrelated-control focus-steal mutation also covered. 106 test methods by static count only. Checker/tests NOT RUN; browser/device/keyboard/screen-reader validation NOT RUN.

## Next unit — Unit 96

Audit selection status announcements and focus behavior with live-region semantics. Confirm status feedback is concise, single-channel, nonduplicated, correctly ordered with state updates, and does not cause scripted focus movement; preserve the named inventory list and polite atomic status region. Source-only; no browser/device/CI execution.

## Completed unit — Unit 96

Audited selection status announcements and focus behavior. The existing task feedback region is the sole chooser-outcome channel (`role=status`, `aria-live=polite`, `aria-atomic=true`); the copy workflow retains its separate polite/atomic region. The named inventory list and its list items remain outside live regions, preventing a second full-list announcement. Accepted feedback follows inventory mutation and render; rejection, empty change, cancellation and clear retain their state-appropriate feedback ordering. Checker now enforces the exact two live regions, one task-status write per chooser outcome, and accepted update/render/announcement order. Five mutation regressions added (111 test methods by static count only). No source focus movement was added; Clear retains its explicit picker focus return. Checker/tests NOT RUN; browser, keyboard, screen-reader, device and CI validation NOT RUN.

## Next unit — Unit 97

Audit dynamic inventory list semantics and accessible state after empty, populated and cleared rerenders; source-only, no browser/device/CI.
