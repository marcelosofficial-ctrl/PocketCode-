# Unit 248 — Window Management API boundary audit

Date: 2026-12-24  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Window Management API. The checker has no `getScreenDetails` pattern, the tests have no multi-screen fixture, and `SECURITY.md` has no screen-topology or window-placement policy. The checker is a finite inline-script scan, not a display monitor.

Window Management is a distinct permission-gated display-topology boundary. It can expose the set of screens, their labels, bounds, and whether a screen is internal or extended. That is separate from U232 Screen Orientation and from U233 Fullscreen. It is unused in the preview, and this audit does not authorize it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from the bytes fetched at the reviewed commit.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` contains no `getScreenDetails`, `ScreenDetails`, `ScreenDetailed`, or `isExtended` pattern.
2. The test module has no inspected window-management identifier and no fixture for permission, screen enumeration, `currentscreenchange`, or `screenschange`. Not a test run.
3. The preview uses viewport CSS and a single page layout. It does not enumerate screens or place windows on a chosen display.
4. `SECURITY.md` does not define a multi-screen, screen-label, or window-placement policy.

**VERIFIED:** no window-management-specific guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future direct `window.getScreenDetails()` call in inline script is not covered by a screen-topology-specific prohibition. Reading `screen.isExtended` is likewise unguarded by a dedicated pattern. Other predicates may still reject some mutations. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface includes `getScreenDetails()`, the `ScreenDetails.screens` collection, per-screen `label`, `left`/`top`/`width`/`height`, `isPrimary`, `isInternal`, `devicePixelRatio`, and change events. Screen labels and layout can identify a user's physical desk setup. Opening or moving windows onto another screen is a placement capability, not an intake feature. A browser permission prompt is not an application decision about fingerprinting, placement, or whether screen data may enter a task or report.

This phone-first intake preview does not need multi-screen topology. It stays outside Slice 1. A future proposal must separately name permission UX, which fields are allowed, whether labels are permitted, and whether any value may be stored or transmitted. Do not treat `window.screen` width/height used for layout as equivalent to `getScreenDetails`.

Upstream specification and browser support were **NOT RESEARCHED**.

## M248-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getScreenDetails`.
- Add inert fixtures for the permissioned details call, screen enumeration, label reads, and change listeners.
- Keep a positive control that ordinary viewport layout remains allowed.
- State that lexical checks do not cover indirect paths.

M248-01 does not authorize checker or test edits, screen prompts, multi-screen placement, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; identifier absence in the four files.
- **INFERRED:** no window-management-specific direct guard in the checker tuple.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, permission prompt, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M248-01 remains owner-gated.

**Unit 248 result:** a distinct Window Management / multi-screen boundary is documented. Do not implement M248-01 without owner approval.
