# Unit 555 — element.animate boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `element.animate`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize the Web Animations API.

`element.animate(keyframes, options)` creates a CSS animation on an element. It is part of the Web Animations API. Distinct from U551 `getAnimations`. The checker's bans do not name this method. The preview does not call element.animate.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`element.animate` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `animate(` pattern specific to elements.
2. The test module has no element.animate fixture. Not a test run.
3. The preview does not call element.animate. Layout is static.
4. `SECURITY.md` does not define an element.animate policy.

**VERIFIED:** no element.animate guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `element.animate(...)` call in inline script is not covered by existing bans or by U551. No claim covers CSS animations.

## Boundary and threat considerations

The relevant surface is creating scripted animations. The preview is a static intake page with no need for the Web Animations API. A scripted animate is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. element.animate can drive visual changes the intake design does not require.

element.animate stays outside Slice 1. A future proposal must separately name why scripted animations would be required. Do not treat U551 as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M555-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `element.animate`.
- Add an inert fixture that calls `element.animate` and does not call `getAnimations`.
- Keep a positive control that ordinary layout remains allowed.
- State that lexical checks do not cover CSS animations unless that unit is added.

M555-01 does not authorize checker or test edits, element.animate, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `element.animate` absence.
- **INFERRED:** no element.animate-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M555-01 remains owner-gated.

**Unit 555 result:** a distinct `element.animate` boundary is documented. Do not implement M555-01 without owner approval.
