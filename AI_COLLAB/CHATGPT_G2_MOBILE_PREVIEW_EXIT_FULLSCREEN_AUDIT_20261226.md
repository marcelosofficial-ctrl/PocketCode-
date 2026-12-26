# Unit 750 — exitFullscreen boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.exitFullscreen`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize exiting fullscreen.

`document.exitFullscreen()` exits fullscreen mode. It is distinct from U749 `requestFullscreen` and from U748 `fullscreenElement`. The preview does not exit fullscreen.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.exitFullscreen` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `exitFullscreen` pattern.
2. The test module has no exitFullscreen fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `exitFullscreen` use.
4. `SECURITY.md` does not define an exitFullscreen policy.

**VERIFIED:** no `exitFullscreen` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.exitFullscreen()` call is not covered by U748 or U749. No claim covers other fullscreen methods as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.exitFullscreen`. Script can exit fullscreen mode. This preview does not exit fullscreen. Exiting fullscreen is not permission to control display state.

`document.exitFullscreen` stays outside Slice 1. A future proposal must keep it separate from `requestFullscreen` and `fullscreenElement`. Do not treat U748 or U749 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M750-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `exitFullscreen`.
- Add an inert fixture that calls `document.exitFullscreen` and does not call `requestFullscreen`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `requestFullscreen` or `fullscreenElement` unless those names are added, and do not cover indirect paths.

M750-01 does not authorize checker or test edits, exiting fullscreen, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `exitFullscreen` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no exitFullscreen-specific direct guard. Other fullscreen methods were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, fullscreen, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M750-01 remains owner-gated.

**Unit 750 result:** a distinct `exitFullscreen` boundary is documented. Do not implement M750-01 without owner approval.
