# Unit 266 — Window Controls Overlay boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Window Controls Overlay API. `windowControlsOverlay` is absent from the checker, tests, preview, and `SECURITY.md`. The checker has no title-bar or installed-window geometry pattern. This audit does not authorize an installed-app title bar.

Window Controls Overlay exposes the geometry of the window-control region (minimize, maximize, close) so an installed desktop web app can draw in the title bar. It is distinct from U248 Window Management, which enumerates screens, and from U250 Badging, which sets an icon badge.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `windowControlsOverlay` was re-scanned on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `windowControlsOverlay` pattern.
2. The test module has no inspected overlay identifier and no fixture for `getTitlebarAreaRect`, `visible`, or `geometrychange`. Not a test run.
3. The preview is a normal browser page with a wrapping header. It does not read title-bar geometry or draw under window controls.
4. `SECURITY.md` does not define an installed-window title-bar or overlay policy.

**VERIFIED:** no Window Controls Overlay guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future direct `navigator.windowControlsOverlay` read in inline script is not covered by an overlay-specific prohibition. Other predicates may still reject some mutations. No claim covers the CSS `titlebar-area-*` env variables, which were not the scanned identifier, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.windowControlsOverlay.visible`, `getTitlebarAreaRect()`, and the `geometrychange` event. Those values describe the installed window's chrome. They are not needed to review a draft on a phone. Painting in the title bar can also hide or crowd the operating-system window controls if mis-laid-out. A browser overlay is not an application decision to become an installed desktop app.

This phone-first preview does not need title-bar geometry. The API stays outside Slice 1. A future proposal must separately name the install display mode, which rect fields may be read, and whether any value may be stored. Do not treat Window Management or the existing header CSS as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M266-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `windowControlsOverlay`.
- Add inert fixtures for `visible`, `getTitlebarAreaRect`, and `geometrychange`.
- Keep a positive control that the existing header layout remains allowed.
- State that lexical checks do not cover CSS env variables or indirect paths.

M266-01 does not authorize checker or test edits, an installed-app title bar, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `windowControlsOverlay` absence in the four files.
- **INFERRED:** no overlay-specific direct guard. CSS `titlebar-area-*` variables were not scanned.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, overlay, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M266-01 remains owner-gated.

**Unit 266 result:** a distinct Window Controls Overlay boundary is documented. Do not implement M266-01 without owner approval.
