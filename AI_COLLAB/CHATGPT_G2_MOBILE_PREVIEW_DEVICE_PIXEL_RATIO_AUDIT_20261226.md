# Unit 760 — devicePixelRatio boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `window.devicePixelRatio`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize device-pixel-ratio access.

`window.devicePixelRatio` returns the ratio of physical pixels to CSS pixels. The preview does not read the device pixel ratio.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.devicePixelRatio` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `devicePixelRatio` pattern.
2. The test module has no devicePixelRatio fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `devicePixelRatio` use.
4. `SECURITY.md` does not define a devicePixelRatio policy.

**VERIFIED:** no `devicePixelRatio` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.devicePixelRatio` read is not covered by existing bans. No claim covers `matchMedia` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.devicePixelRatio`. Script can read the device pixel ratio, which can contribute to fingerprinting. This preview does not read the device pixel ratio. Reading the device pixel ratio is not permission to adapt rendering or to fingerprint the device.

`window.devicePixelRatio` stays outside Slice 1. A future proposal must separately name `matchMedia`. Do not treat ordinary window access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M760-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `devicePixelRatio`.
- Add an inert fixture that reads `window.devicePixelRatio` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `matchMedia` unless that name is added, and do not cover indirect paths.

M760-01 does not authorize checker or test edits, device-pixel-ratio access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `devicePixelRatio` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no devicePixelRatio-specific direct guard. `matchMedia` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, pixel ratio, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M760-01 remains owner-gated.

**Unit 760 result:** a distinct `devicePixelRatio` boundary is documented. Do not implement M760-01 without owner approval.
