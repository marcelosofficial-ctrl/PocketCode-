# Unit 280 — HTML dialog boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the HTML dialog element. `<dialog`, `showModal`, and `HTMLDialogElement` are absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a modal dialog.

`<dialog>` with `showModal()` puts an element in the top layer and marks the rest of the page inert. That is distinct from U277 Popover, which does not make the page inert in the same way, and from the preview's existing polite status regions.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | HTML checks and `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview markup and script |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `<dialog`, `showModal`, and `HTMLDialogElement` were re-scanned on 2026-12-25.

## Verified repository observations

1. The checker has no `dialog`, `showModal`, or `HTMLDialogElement` pattern. Its status checks require the existing polite regions. They do not name a modal dialog.
2. The test module has no dialog fixture for `showModal`, `close`, or `returnValue`. Not a test run.
3. The preview has no `<dialog>` element and does not call `showModal`.
4. `SECURITY.md` does not define a modal-dialog policy.

**VERIFIED:** no dialog guard, fixture, preview element, or SECURITY policy was found.

**INFERRED:** a future `<dialog>` plus `showModal()` is not covered by a dialog-specific prohibition. U277 does not supply that coverage. No claim covers the `inert` attribute used on its own, or indirect paths.

## Boundary and threat considerations

The relevant surface is the `<dialog>` element, `show()`, `showModal()`, `close()`, and the `cancel` event. A modal dialog can cover the Run explanation, the file rules, and the disabled Run control, and it can make the rest of the page unreachable until it closes. That can hide a boundary statement. A browser dialog is not permission to replace the page's visible limits.

Dialogs stay outside Slice 1. A future proposal must separately name what the dialog may cover and how the boundary text remains available while it is open. Do not treat the Popover audit or the status region as this element.

Upstream specification and browser support were **NOT RESEARCHED**.

## M280-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider forbidden patterns for `<dialog` and `showModal`.
- Add an inert fixture that calls `showModal` without using `popover`.
- Keep a positive control that the existing status regions remain allowed.
- State that lexical checks do not cover a standalone `inert` attribute unless that unit is added, and do not cover indirect paths.

M280-01 does not authorize checker or test edits, a dialog, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `<dialog`, `showModal`, and `HTMLDialogElement` absence.
- **INFERRED:** no dialog-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, dialog, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M280-01 remains owner-gated.

**Unit 280 result:** a distinct HTML dialog boundary is documented. Do not implement M280-01 without owner approval.
