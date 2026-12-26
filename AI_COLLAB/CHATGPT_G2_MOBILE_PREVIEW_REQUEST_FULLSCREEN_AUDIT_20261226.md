# Unit 749 — requestFullscreen boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `requestFullscreen`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize fullscreen requests.

`element.requestFullscreen()` requests that the element enter fullscreen. It is distinct from U748 `fullscreenElement`. The preview does not request fullscreen.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`requestFullscreen` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `requestFullscreen` pattern.
2. The test module has no requestFullscreen fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `requestFullscreen` use.
4. `SECURITY.md` does not define a requestFullscreen policy.

**VERIFIED:** no `requestFullscreen` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `element.requestFullscreen()` call is not covered by U748 or by existing bans. No claim covers `exitFullscreen` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `requestFullscreen`. Script can request that an element enter fullscreen. This preview does not request fullscreen. Requesting fullscreen is not permission to take over the display.

`requestFullscreen` stays outside Slice 1. A future proposal must separately name `exitFullscreen` and keep it distinct from `fullscreenElement`. Do not treat U748 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M749-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `requestFullscreen`.
- Add an inert fixture that calls `requestFullscreen` and does not call `exitFullscreen`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `exitFullscreen` or `fullscreenElement` unless those names are added, and do not cover indirect paths.

M749-01 does not authorize checker or test edits, fullscreen requests, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `requestFullscreen` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no requestFullscreen-specific direct guard. `exitFullscreen` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, fullscreen, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M749-01 remains owner-gated.

**Unit 749 result:** a distinct `requestFullscreen` boundary is documented. Do not implement M749-01 without owner approval.
