# Unit 551 — getAnimations boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `getAnimations`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize listing animations.

`element.getAnimations()` and `document.getAnimations()` return running animations. `element.animate` was absent in an earlier scan of these pins and is not this method. U466 covered `startViewTransition`, which is a view transition, not this list. The preview does not animate.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`getAnimations` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getAnimations` pattern.
2. The test module has no getAnimations fixture. Not a test run.
3. The preview does not list or cancel animations.
4. `SECURITY.md` does not define an animation-list policy.

**VERIFIED:** no `getAnimations` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `getAnimations()` call is not covered by U466. No claim covers `element.animate` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `getAnimations`. The list can be cancelled, finished, or reversed. That can hide or reveal text by stopping an animation the page did not declare in the audited source. This preview does not run animations. An animation list is not permission to take over motion on the page.

`getAnimations` stays outside Slice 1. A future proposal must separately name `element.animate`. Do not treat U466 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M551-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getAnimations`.
- Add an inert fixture that calls `getAnimations` and does not call `startViewTransition` or `element.animate`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `element.animate` unless that name is added, and do not cover indirect paths.

M551-01 does not authorize checker or test edits, animations, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getAnimations` absence.
- **INFERRED:** no getAnimations-specific direct guard. `element.animate` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, animation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M551-01 remains owner-gated.

**Unit 551 result:** a distinct `getAnimations` boundary is documented. Do not implement M551-01 without owner approval.
