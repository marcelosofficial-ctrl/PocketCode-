# Unit 226 — Window.print dialog and print lifecycle audit

**Date:** 2026-12-11  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed starting HEAD:** `effbf43136539c073255caf04e49e943730882b3`  
**Scope:** script-initiated browser print UI via `Window.print()`, plus the associated `beforeprint` / `afterprint` lifecycle hooks. Static repository review and public standards research only. No print dialog, printer, PDF destination or browser UI was opened.

## Scope and separation

The HTML `Window.print()` method prompts the user to print the current document. Depending on the user agent and platform, the browser can offer a physical print or a PDF representation. The method can block while the dialog is open. The HTML Standard also defines `beforeprint` and `afterprint` events around the printing steps; script can mutate the document before the print representation is created and restore it afterwards.

This is distinct from:
- U194 File System Access API writes and U195 Web Share API egress: print is a browser-managed physical/PDF output path, not a script-created file handle or Web Share operation.
- U199 inline HTML event-handler attributes: this audit concerns JavaScript API invocation and event registration; markup event-handler attributes are already a separate boundary.
- U204–U206 resource-loading sinks, U223 Web Audio, U224 media-element playback and U225 Web Speech: unrelated APIs.
- Ordinary `print(...)` in Python or other source text, CSS `@media print` / `@page` styling, and user-agent native print UI invoked directly by the user.

In scope: direct `window.print()` / `print()` access in inline scripts; direct `beforeprint` and `afterprint` registration through `addEventListener`, and `onbeforeprint` / `onafterprint` JavaScript property assignment. Out of scope: aliases, computed-property and indirect invocation (separate U197/U198/U207 pattern families); HTML event-handler attributes (U199); CSS print styling; browser-native printing without page script; print destination policy, printer drivers, PDF file-system behavior, platform-specific UI, sandbox flags, deployed iframe configuration and actual browser/device behavior.

## Exact source pins

The active branch resolved to starting HEAD `effbf43136539c073255caf04e49e943730882b3`. Its latest five commits were:
1. `effbf43136539c073255caf04e49e943730882b3` — U225 checkpoint;
2. `ff4613cd39c8955ef6c6fa3848aa7856a99589ad` — U225 START_HERE;
3. `78dbbc7c2fc0679bdfb7cc819422478043d03721` — U225 NEXT_TASK;
4. `598b400143e89e7bf80b1aa6626a87d5bde706d1` — U225 STATE;
5. `34a18434819efaf8cc0d97d1d085d24af990115b` — U225 INDEX.

| File | Blob SHA | Inspected |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | 812 lines |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 1,431 lines; 252 statically counted `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224 lines |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | 36 lines |

These four source blobs are unchanged from U225. The 252 test-method count is a static count, not an executed test result.

## Verified repository observations

1. The checker's `FORBIDDEN_SCRIPT` tuple has no `window.print`, `\.print()`, `beforeprint`, `afterprint`, `onbeforeprint` or `onafterprint` predicate.
2. The checker extracts inline `<script>` blocks and scans those blocks against the fixed tuple. It does not identify the print dialog or print lifecycle as a forbidden browser capability. A direct `window.print()` call therefore has no print-specific match.
3. The checker has static markup checks for external script/resource references, downloadable-output controls and selected other boundaries. Those do not detect a JavaScript print dialog invocation or lifecycle registration.
4. The pinned test module contains no focused `window.print()`, `beforeprint`, `afterprint`, `onbeforeprint` or `onafterprint` mutation fixture. Existing clipboard and file-picker tests do not establish print coverage.
5. The preview contains no browser `window.print()` call or print lifecycle handler. It does contain Python example source with `print(f"Loaded …")`; that is Python sample text, not a browser print API call.
6. `SECURITY.md` has no explicit print/PDF output disclosure or policy.
7. Prior U194/U195 file-write and share audits do not test the browser's native print/PDF prompt; U199 covers HTML event-handler attributes, not direct script API calls. This is a distinct, narrow coverage boundary.

## Finding — script-initiated print output is outside explicit checker coverage

**VERIFIED:** no print-specific predicate or focused fixture exists in the pinned checker/test suite; the preview does not invoke the browser print API; and the security checklist has no explicit print-output policy.

**INFERRED:** direct inline-script `window.print()` / `print()` calls and JavaScript registration of print lifecycle hooks are not rejected by a print-specific checker rule. This is a static source inference only. It does not prove that a browser will open a dialog, permit printing from a sandboxed frame, expose a printer, offer Save as PDF, or successfully produce output.

The HTML Living Standard says `window.print()` prompts the user to print the page and describes printing steps for obtaining a physical form or its PDF representation. It defines `beforeprint` before offering the output opportunity and `afterprint` after it; handlers can annotate or mutate the document used for printing and restore the page afterwards. MDN confirms that the print method opens the print dialog and blocks while it is open, and that the events fire around printing/preview. Actual behavior remains user-agent and platform controlled.

For PocketCode's intake-only preview, this matters because the page contains an editable source draft and selected-file metadata. If print is permitted, a user may intentionally or inadvertently create a physical/PDF copy of the visible page, including content shown in the browser. This is not an automatic network transmission and the user agent mediates the output opportunity; do not overstate it as silent upload or direct filesystem access. Print event handlers can also change what the print representation contains. The current preview does not do either.

## M226-01 — bounded regression proposal (owner-gated)

If Slice 1 policy intends to exclude programmatic print output, consider inert source-only fixtures for:
- direct `window.print()` and unqualified `print()` in inline scripts;
- `addEventListener("beforeprint"|"afterprint", …)` and direct `onbeforeprint` / `onafterprint` property assignment;
- positive controls for Python `print()` in the sample source, ordinary prose mentioning printing, CSS `@media print` / `@page`, and unrelated `print` identifiers.

Keep the matcher narrow and API-aware. Avoid banning the generic token `print`, CSS print styling, or normal explanatory text. Do not duplicate U199's inline HTML event-handler attribute scope or broaden into aliases/computed/indirect calls without a separately scoped review.

**Owner gate:** M226-01 is a proposal only. No checker/test edits, browser print invocation, printer/PDF output, new export feature, policy/deployment/iframe changes, runtime/provider/host/storage/transport selection, external submission, account creation or spend is authorized by this audit.

## Evidence and limits

- **VERIFIED:** active branch starting HEAD/latest five; exact checker/test/preview/SECURITY blob pins; no print-specific guard or focused fixture; preview has no browser print API call; Python sample's `print()` is not browser printing.
- **INFERRED:** direct script-initiated print and lifecycle-hook calls are not caught by a print-specific checker rule.
- **UNKNOWN:** user-agent print availability; user activation behavior; sandbox/iframe effect in a deployed page; printer/PDF destinations; platform handling; whether a given print dialog is suppressed.
- **NOT RUN:** checker, Python tests, CI, browser, print dialog, printer, PDF generation, file export or device validation.
- **UNCHANGED:** no source/test/preview/SECURITY/deployment edits; no account, provider workload, external submission or spend.
- **OWNER GATE:** M226-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 226 result:** the browser's native print/PDF output path is distinct from file-write and share APIs, unused in the current preview, and lacks a dedicated checker/test guard. Next: U227 — refresh the queue and inspect a genuinely separate unreviewed boundary.

## Public technical references

- WHATWG, [HTML Living Standard — Printing](https://html.spec.whatwg.org/multipage/timers-and-user-prompts.html#printing) (print invocation, physical/PDF output opportunity, sandboxed-modal behavior and lifecycle event order; last updated 2026-12-10).
- MDN, [Window.print()](https://developer.mozilla.org/en-US/docs/Web/API/Window/print) (opens print dialog; may block while open).
- MDN, [Window: beforeprint event](https://developer.mozilla.org/en-US/docs/Web/API/Window/beforeprint_event) and [Window: afterprint event](https://developer.mozilla.org/en-US/docs/Web/API/Window/afterprint_event) (document mutation/restoration around printing or print preview).
- MDN, [Printing](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Printing) (print-specific CSS and lifecycle-event guidance).
