# Unit 773 — maxTouchPoints boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.maxTouchPoints`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize max-touch-points access.

`navigator.maxTouchPoints` returns the maximum number of simultaneous touch points. The preview does not read the max touch points.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.maxTouchPoints` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `maxTouchPoints` pattern.
2. The test module has no maxTouchPoints fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `maxTouchPoints` use.
4. `SECURITY.md` does not define a maxTouchPoints policy.

**VERIFIED:** no `maxTouchPoints` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.maxTouchPoints` read is not covered by existing bans. No claim covers touch-event listeners as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.maxTouchPoints`. Script can read the maximum number of simultaneous touch points, which can contribute to fingerprinting. This preview does not read the max touch points. Reading the max touch points is not permission to handle touch events or to fingerprint the device.

`navigator.maxTouchPoints` stays outside Slice 1. A future proposal must separately name touch-event listeners. Do not treat ordinary navigator access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M773-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `maxTouchPoints`.
- Add an inert fixture that reads `navigator.maxTouchPoints` and does not add a touch listener.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover touch-event listeners unless those names are added, and do not cover indirect paths.

M773-01 does not authorize checker or test edits, max-touch-points access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `maxTouchPoints` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no maxTouchPoints-specific direct guard. Touch-event listeners were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, touch, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M773-01 remains owner-gated.

**Unit 773 result:** a distinct `maxTouchPoints` boundary is documented. Do not implement M773-01 without owner approval.
