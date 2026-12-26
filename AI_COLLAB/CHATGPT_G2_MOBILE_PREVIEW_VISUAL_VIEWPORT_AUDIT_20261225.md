# Unit 404 — visualViewport boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `visualViewport`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize reading the visual viewport.

`window.visualViewport` reports the visible area after pinch-zoom and after the on-screen keyboard opens. It also fires `resize` and `scroll` events. That is distinct from U403 `matchMedia`, from U339 `window.innerWidth`, and from the Virtual Keyboard API. This unit does not claim those other audits cover this object.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`visualViewport` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `visualViewport` pattern.
2. The test module has no visual-viewport fixture for `offsetTop`, `scale`, or a resize listener. Not a test run.
3. The preview does not read `visualViewport`. Its layout is static CSS plus the 560px breakpoint.
4. `SECURITY.md` does not define a visual-viewport policy.

**VERIFIED:** no visual-viewport guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `visualViewport.addEventListener("resize", ...)` call is not covered by the `matchMedia` audit or by an `innerWidth` audit. No claim covers the Virtual Keyboard API, which is a different name, or indirect paths.

## Boundary and threat considerations

The relevant surface is `visualViewport.height`, `width`, `offsetLeft`, `offsetTop`, `scale`, and the resize and scroll events. On a phone, the height shrinks when the keyboard opens. The scale changes when the user pinches. Those numbers describe the device and the gesture. They can also be used to keep a control visible above the keyboard. This preview does not need that yet. A viewport reading is not permission to track zoom or keyboard geometry.

`visualViewport` stays outside Slice 1. A future proposal must separately name which fields may be read and whether a listener may run continuously. Do not treat U403 as this object.

Upstream specification and browser support were **NOT RESEARCHED**.

## M404-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `visualViewport`.
- Add an inert fixture that reads `scale` and does not call `matchMedia`.
- Keep a positive control that the existing static layout remains allowed.
- State that lexical checks do not cover the Virtual Keyboard API unless that name is added, and do not cover indirect paths.

M404-01 does not authorize checker or test edits, viewport tracking, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `visualViewport` absence.
- **INFERRED:** no visual-viewport-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, viewport, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M404-01 remains owner-gated.

**Unit 404 result:** a distinct `visualViewport` boundary is documented. Do not implement M404-01 without owner approval.
