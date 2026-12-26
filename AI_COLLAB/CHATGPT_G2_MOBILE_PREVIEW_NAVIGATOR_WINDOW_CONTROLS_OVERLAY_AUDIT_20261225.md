# Unit 575 — navigator.windowControlsOverlay boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not access `navigator.windowControlsOverlay`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize Window Controls Overlay access.

`navigator.windowControlsOverlay` returns a WindowControlsOverlay object for title-bar geometry. It is part of the Window Controls Overlay API. Distinct from ordinary layout. The checker's bans do not name this property. The preview does not access navigator.windowControlsOverlay.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.windowControlsOverlay` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `windowControlsOverlay` pattern.
2. The test module has no windowControlsOverlay fixture. Not a test run.
3. The preview does not access navigator.windowControlsOverlay. Layout is static.
4. `SECURITY.md` does not define a windowControlsOverlay policy.

**VERIFIED:** no windowControlsOverlay guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.windowControlsOverlay` access in inline script is not covered by existing bans. No claim covers ordinary CSS.

## Boundary and threat considerations

The relevant surface is title-bar overlay geometry. The preview is a static intake page with no need for window-controls geometry. A scripted access is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. windowControlsOverlay can expose title-bar regions the intake design does not require.

navigator.windowControlsOverlay stays outside Slice 1. A future proposal must separately name why window-controls geometry would be required. Do not treat ordinary CSS as this property.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M575-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `windowControlsOverlay`.
- Add an inert fixture that accesses `navigator.windowControlsOverlay` and does not use ordinary CSS.
- Keep a positive control that ordinary layout remains allowed.
- State that lexical checks do not cover ordinary CSS unless that unit is added.

M575-01 does not authorize checker or test edits, windowControlsOverlay, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `windowControlsOverlay` absence.
- **INFERRED:** no windowControlsOverlay-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M575-01 remains owner-gated.

**Unit 575 result:** a distinct `navigator.windowControlsOverlay` boundary is documented. Do not implement M575-01 without owner approval.
