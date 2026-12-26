# Unit 442 — fullscreenchange boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not listen for `fullscreenchange`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a fullscreen-change listener.

`fullscreenchange` fires on the document when an element enters or leaves fullscreen. U427 is the request to enter. U431 is the request to leave. U418 is the element currently in fullscreen. The event name matches none of those.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`fullscreenchange` was re-scanned across those bytes on 2026-12-25. `fullscreenerror` was not this event.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `fullscreenchange` pattern.
2. The test module has no fullscreenchange fixture. Not a test run.
3. The preview does not add a `fullscreenchange` listener.
4. `SECURITY.md` does not define a fullscreen-change policy.

**VERIFIED:** no `fullscreenchange` guard, fixture, preview listener, or SECURITY policy was found.

**INFERRED:** a future `document.addEventListener("fullscreenchange", ...)` call is not covered by U418, U427, or U431. No claim covers `fullscreenerror`, which was not this event, or indirect paths.

## Boundary and threat considerations

The relevant surface is the `fullscreenchange` listener. It runs when fullscreen starts or ends, including when the user presses Esc. The handler can then read `fullscreenElement` or change the page. This preview does not use fullscreen, so it has nothing to react to. A change listener is not permission to treat fullscreen as a mode of the product.

`fullscreenchange` stays outside Slice 1. A future proposal must separately name what the handler may do. Do not treat U427 or U431 as this event.

Upstream specification and browser support were **NOT RESEARCHED**.

## M442-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `fullscreenchange`.
- Add an inert fixture that listens for `fullscreenchange` and does not call `requestFullscreen` or `exitFullscreen`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `fullscreenerror` unless that name is added, and do not cover indirect paths.

M442-01 does not authorize checker or test edits, fullscreen, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `fullscreenchange` absence.
- **INFERRED:** no fullscreenchange-specific direct guard. `fullscreenerror` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, fullscreen, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M442-01 remains owner-gated.

**Unit 442 result:** a distinct `fullscreenchange` boundary is documented. Do not implement M442-01 without owner approval.
