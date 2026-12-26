# Unit 477 — showPopover boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `showPopover`. `showPopover`, `hidePopover`, and `togglePopover` are absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize the Popover API.

`element.showPopover()` opens a top-layer popover. That is distinct from `window.open` and from a `<dialog>` modal. `showModal` was not this scan. The preview renders the boundary text in the normal document, not in a popover.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`showPopover`, `hidePopover`, and `togglePopover` were re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `showPopover` pattern.
2. The test module has no popover fixture. Not a test run.
3. The preview does not call `showPopover`, `hidePopover`, or `togglePopover`.
4. `SECURITY.md` does not define a popover policy.

**VERIFIED:** no popover-method guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `showPopover()` call is not covered by the `window.open` ban if that ban does not spell this name. No claim covers a `popover` attribute, `showModal`, or indirect paths.

## Boundary and threat considerations

The relevant surface is `showPopover`. A popover can cover the boundary text or move the draft into a layer the page did not have. It can also be opened by a `popovertarget` button without this method. This preview keeps its text in the document flow. A popover is not permission to cover or relocate the boundary.

`showPopover` stays outside Slice 1. A future proposal must separately name the popover attribute and `showModal`. Do not treat `window.open` as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M477-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `showPopover`.
- Add an inert fixture that calls `showPopover` and does not call `window.open` or `showModal`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover a `popover` attribute or `showModal` unless those names are added, and do not cover indirect paths.

M477-01 does not authorize checker or test edits, popovers, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `showPopover`, `hidePopover`, and `togglePopover` absence.
- **INFERRED:** no showPopover-specific direct guard. `showModal` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, popover, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M477-01 remains owner-gated.

**Unit 477 result:** a distinct `showPopover` boundary is documented. Do not implement M477-01 without owner approval.
