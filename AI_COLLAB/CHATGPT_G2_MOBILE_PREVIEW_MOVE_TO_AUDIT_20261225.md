# Unit 546 — moveTo boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `moveTo`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize moving the browser window.

`window.moveTo(x, y)` tries to move the window to a screen position. `resizeTo` is a different method and was not this call. Browsers often ignore this on a normal tab. A script-opened window is the case where it can work. The preview does not move a window.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`moveTo` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `moveTo` pattern.
2. The test module has no moveTo fixture. Not a test run.
3. The preview does not call `moveTo` or `moveBy`.
4. `SECURITY.md` does not define a window-move policy.

**VERIFIED:** no `moveTo` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `window.moveTo` call is not covered by the `window.open` ban if that ban does not spell this name. No claim covers `resizeTo` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `moveTo`. If it is honored, the window leaves the place the user put it. That can hide the boundary text behind another window or move it off a shared screen. This preview does not control the window chrome. Moving the window is not permission to reposition the browser.

`moveTo` stays outside Slice 1. A future proposal must separately name `resizeTo` and `moveBy`. Do not treat `window.open` as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M546-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `moveTo`.
- Add an inert fixture that calls `moveTo` and does not call `resizeTo`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `resizeTo` unless that unit is added, and do not cover indirect paths.

M546-01 does not authorize checker or test edits, window moves, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `moveTo` absence.
- **INFERRED:** no moveTo-specific direct guard. `resizeTo` was not this unit.
- **UNKNOWN:** browser enforcement and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, window chrome, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M546-01 remains owner-gated.

**Unit 546 result:** a distinct `moveTo` boundary is documented. Do not implement M546-01 without owner approval.
