# Unit 445 — fullscreenerror boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not listen for `fullscreenerror`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a fullscreen-error listener.

`fullscreenerror` fires when a fullscreen request fails. U442 is `fullscreenchange`, which fires on success or exit. U427 is the request. The error event is a different name.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`fullscreenerror` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `fullscreenerror` pattern.
2. The test module has no fullscreenerror fixture. Not a test run.
3. The preview does not listen for `fullscreenerror`.
4. `SECURITY.md` does not define a fullscreen-error policy.

**VERIFIED:** no `fullscreenerror` guard, fixture, preview listener, or SECURITY policy was found.

**INFERRED:** a future `fullscreenerror` listener is not covered by U442 or U427. No claim covers the rejected promise from `requestFullscreen`, which is a different spelling, or indirect paths.

## Boundary and threat considerations

The relevant surface is the `fullscreenerror` listener. It runs when fullscreen is denied, for example because the call was not from a user gesture. A handler can retry or change the page. This preview does not request fullscreen, so it has no failure to handle. An error listener is not permission to attempt fullscreen.

`fullscreenerror` stays outside Slice 1. A future proposal must separately name what the handler may do. Do not treat U442 as this event.

Upstream specification and browser support were **NOT RESEARCHED**.

## M445-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `fullscreenerror`.
- Add an inert fixture that listens for `fullscreenerror` and does not listen for `fullscreenchange` or call `requestFullscreen`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover a rejected fullscreen promise unless that call is also named, and do not cover indirect paths.

M445-01 does not authorize checker or test edits, fullscreen, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `fullscreenerror` absence.
- **INFERRED:** no fullscreenerror-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, fullscreen, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M445-01 remains owner-gated.

**Unit 445 result:** a distinct `fullscreenerror` boundary is documented. Do not implement M445-01 without owner approval.
