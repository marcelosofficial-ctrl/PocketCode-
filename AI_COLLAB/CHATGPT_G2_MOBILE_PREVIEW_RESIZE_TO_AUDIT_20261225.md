# Unit 547 — resizeTo boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `resizeTo`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize resizing the browser window.

`window.resizeTo(width, height)` tries to set the window size. U546 covered `moveTo`, which changes position. This method changes size. Browsers often ignore it on a normal tab. The preview does not resize a window.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`resizeTo` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `resizeTo` pattern.
2. The test module has no resizeTo fixture. Not a test run.
3. The preview does not call `resizeTo` or `resizeBy`.
4. `SECURITY.md` does not define a window-resize policy.

**VERIFIED:** no `resizeTo` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `window.resizeTo` call is not covered by U546. No claim covers `resizeBy` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `resizeTo`. If it is honored, the window can shrink until the boundary text is clipped, or grow over other windows. This preview uses the size the browser gives it. Resizing the window is not permission to change the chrome.

`resizeTo` stays outside Slice 1. A future proposal must separately name `resizeBy`. Do not treat U546 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M547-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `resizeTo`.
- Add an inert fixture that calls `resizeTo` and does not call `moveTo`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `resizeBy` unless that name is added, and do not cover indirect paths.

M547-01 does not authorize checker or test edits, window resizing, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `resizeTo` absence.
- **INFERRED:** no resizeTo-specific direct guard. `resizeBy` was not this unit.
- **UNKNOWN:** browser enforcement and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, window chrome, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M547-01 remains owner-gated.

**Unit 547 result:** a distinct `resizeTo` boundary is documented. Do not implement M547-01 without owner approval.
