# Unit 602 — visualViewport.scale boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not access `visualViewport.scale`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize visual-viewport scale queries.

`visualViewport.scale` returns the pinch-zoom scale factor of the visual viewport. It is part of the Visual Viewport API. Distinct from ordinary devicePixelRatio. The checker's bans do not name this property. The preview does not query visualViewport.scale.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`visualViewport.scale` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `visualViewport` pattern.
2. The test module has no visualViewport.scale fixture. Not a test run.
3. The preview does not query visualViewport.scale. Layout is static.
4. `SECURITY.md` does not define a visualViewport.scale policy.

**VERIFIED:** no visualViewport.scale guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `visualViewport.scale` access in inline script is not covered by existing bans. No claim covers devicePixelRatio.

## Boundary and threat considerations

The relevant surface is the visual-viewport pinch-zoom scale. The preview is a static intake page with no need for zoom-scale detection. A scripted query is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. visualViewport.scale can fingerprint zoom state the intake design does not require.

visualViewport.scale stays outside Slice 1. A future proposal must separately name why visual-viewport scale would be required. Do not treat devicePixelRatio as this property.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M602-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `visualViewport`.
- Add an inert fixture that accesses `visualViewport.scale` and does not use devicePixelRatio.
- Keep a positive control that ordinary layout remains allowed.
- State that lexical checks do not cover devicePixelRatio unless that unit is considered.

M602-01 does not authorize checker or test edits, visualViewport.scale, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `visualViewport.scale` absence.
- **INFERRED:** no visualViewport.scale-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M602-01 remains owner-gated.

**Unit 602 result:** a distinct `visualViewport.scale` boundary is documented. Do not implement M602-01 without owner approval.
