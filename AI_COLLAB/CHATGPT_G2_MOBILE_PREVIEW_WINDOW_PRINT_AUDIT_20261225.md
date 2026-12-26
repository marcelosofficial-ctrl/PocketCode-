# Unit 425 — window.print boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `window.print`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize printing the page.

`window.print()` opens the browser print flow for the current document. The printed view can include the textarea. That is distinct from the Copy control, which writes one illustrative sample to the clipboard, and from a file download. The preview has no print button and no print stylesheet hook in script.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.print` was re-scanned across those bytes on 2026-12-25. A search for the identifier `print(` was not used, because that spelling is too broad. The scanned token was `window.print`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `window.print` pattern.
2. The test module has no print fixture. Not a test run.
3. The preview does not call `window.print`. There is no scripted print dialog.
4. `SECURITY.md` does not define a print policy.

**VERIFIED:** no `window.print` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `window.print()` call in inline script is not covered by the clipboard checks. No claim covers a user using the browser's own print command, which is outside the file, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.print()`. The browser may show a dialog, and the user may print or save a PDF. The textarea's current text can appear on that page. This preview's contract is that the draft stays in the page until the user copies the illustrative sample or leaves. A scripted print is a way to push the draft into another system without calling `fetch`. A print dialog is not permission to export the draft.

`window.print` stays outside Slice 1. A future proposal must separately name whether the draft may appear in a printed view. Do not treat the Copy control as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M425-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `window.print`.
- Add an inert fixture that calls `window.print()` and does not call `clipboard.writeText`.
- Keep a positive control that the existing Copy handler remains allowed.
- State that lexical checks do not cover the browser's own menu command, and do not cover indirect paths.

M425-01 does not authorize checker or test edits, printing, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `window.print` absence.
- **INFERRED:** no window.print-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, print, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M425-01 remains owner-gated.

**Unit 425 result:** a distinct `window.print` boundary is documented. Do not implement M425-01 without owner approval.
