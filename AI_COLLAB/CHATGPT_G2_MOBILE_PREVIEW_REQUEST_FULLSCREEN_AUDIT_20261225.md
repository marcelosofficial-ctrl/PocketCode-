# Unit 427 — requestFullscreen boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `requestFullscreen`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize fullscreen.

`Element.requestFullscreen()` asks the browser to show an element fullscreen. U418 documented `fullscreenElement`, which is the element already in fullscreen, not the request. `exitFullscreen` and `webkitRequestFullscreen` were absent in the same scan and are not this unit. `window.opener` is already U353. This number was not reused for it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`requestFullscreen`, `exitFullscreen`, and `webkitRequestFullscreen` were re-scanned across those bytes on 2026-12-25. All three were absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `requestFullscreen` pattern.
2. The test module has no fullscreen-request fixture. Not a test run.
3. The preview does not request fullscreen. It has no fullscreen button.
4. `SECURITY.md` does not define a fullscreen policy.

**VERIFIED:** no `requestFullscreen` guard, fixture, preview call, or SECURITY policy was found. `exitFullscreen` and `webkitRequestFullscreen` are also absent and are not this unit.

**INFERRED:** a future `element.requestFullscreen()` call is not covered by U418. No claim covers the Fullscreen API permission or the browser's own fullscreen gesture, or indirect paths.

## Boundary and threat considerations

The relevant surface is `requestFullscreen()` and its navigation-UI option. Fullscreen hides the browser chrome and can cover the whole screen, including the boundary text if the wrong element is chosen. This preview is a normal page. A fullscreen request is not permission to take the screen.

`requestFullscreen` stays outside Slice 1. A future proposal must separately name which element may go fullscreen and how the boundary text stays visible. Do not treat U418 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M427-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `requestFullscreen`.
- Add an inert fixture that calls `requestFullscreen` and does not read `fullscreenElement`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `exitFullscreen` or a webkit-prefixed name unless those names are added, and do not cover indirect paths.

M427-01 does not authorize checker or test edits, fullscreen, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `requestFullscreen`, `exitFullscreen`, and `webkitRequestFullscreen` absence.
- **INFERRED:** no requestFullscreen-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, fullscreen, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M427-01 remains owner-gated.

**Unit 427 result:** a distinct `requestFullscreen` boundary is documented. Do not implement M427-01 without owner approval. `window.opener` remains U353.
