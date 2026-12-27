# Unit 844 — requestAnimationFrame boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `requestAnimationFrame`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize requestAnimationFrame access.

`requestAnimationFrame` schedules a callback for the next animation frame. It is distinct from U841 `requestIdleCallback` and U707 `setTimeout`. The preview does not access requestAnimationFrame.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`requestAnimationFrame` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `requestAnimationFrame` pattern.
2. The test module has no requestAnimationFrame fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `requestAnimationFrame` use.
4. `SECURITY.md` does not define a requestAnimationFrame policy.

**VERIFIED:** no `requestAnimationFrame` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `requestAnimationFrame` access is not covered by existing scheduling bans. No claim covers other frame properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `requestAnimationFrame`. Script can schedule visual update callbacks. This preview does not access requestAnimationFrame. Accessing requestAnimationFrame is not permission to animate or measure frames.

`requestAnimationFrame` stays outside Slice 1. A future proposal must separately name related animation properties. Do not treat timeout or idle access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M844-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `requestAnimationFrame`.
- Add an inert fixture that calls `requestAnimationFrame` and does not use the result for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `cancelAnimationFrame` or related properties unless those names are added, and do not cover indirect paths.

M844-01 does not authorize checker or test edits, requestAnimationFrame access, animation, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `requestAnimationFrame` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no requestAnimationFrame-specific direct guard. Related animation properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, requestAnimationFrame, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M844-01 remains owner-gated.

**Unit 844 result:** a distinct `requestAnimationFrame` boundary is documented. Do not implement M844-01 without owner approval.
