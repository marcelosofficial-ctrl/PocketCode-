# Unit 503 — showModal boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `showModal`. `showModal` and `HTMLDialogElement` are absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a modal dialog.

`dialog.showModal()` opens a modal `<dialog>` and traps focus. U477 covered `showPopover`, which is a popover, not a modal dialog. `window.alert` is a different call if a ban for it already exists. The preview does not use a dialog.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`showModal` and `HTMLDialogElement` were re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `showModal` pattern and no `HTMLDialogElement` pattern.
2. The test module has no dialog fixture. Not a test run.
3. The preview does not call `showModal` and does not contain `HTMLDialogElement`.
4. `SECURITY.md` does not define a dialog policy.

**VERIFIED:** no `showModal` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `dialog.showModal()` call is not covered by U477. No claim covers a `<dialog>` tag by itself, which was not this method, or `window.alert`, or indirect paths.

## Boundary and threat considerations

The relevant surface is `showModal`. A modal sits above the page, traps focus, and can cover the boundary text. It can also hold a copy of the draft outside the textarea. `close()` returns a value. This preview keeps its UI in normal flow. A modal is not permission to cover the page or trap the keyboard.

`showModal` stays outside Slice 1. A future proposal must separately name the `<dialog>` element and `showPopover`. Do not treat U477 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M503-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `showModal`.
- Add an inert fixture that calls `showModal` and does not call `showPopover`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover a `<dialog>` tag or `window.alert` unless those names are added, and do not cover indirect paths.

M503-01 does not authorize checker or test edits, modal dialogs, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `showModal` and `HTMLDialogElement` absence.
- **INFERRED:** no showModal-specific direct guard. A `<dialog>` tag was not this method.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, dialog, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M503-01 remains owner-gated.

**Unit 503 result:** a distinct `showModal` boundary is documented. Do not implement M503-01 without owner approval.
