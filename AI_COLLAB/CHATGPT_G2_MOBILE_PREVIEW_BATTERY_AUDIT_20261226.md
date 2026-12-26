# Unit 743 — battery boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.getBattery`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize battery-status access.

`navigator.getBattery()` returns a promise that resolves to a BatteryManager. The preview does not access battery status.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.getBattery` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getBattery` pattern.
2. The test module has no getBattery fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `getBattery` use.
4. `SECURITY.md` does not define a getBattery policy.

**VERIFIED:** no `getBattery` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.getBattery()` call is not covered by existing bans. No claim covers other battery events as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.getBattery`. Script can read charging status and battery level. This preview does not access battery status. Accessing battery status is not permission to fingerprint the device or to adapt behavior based on battery conditions.

`navigator.getBattery` stays outside Slice 1. A future proposal must separately name battery events. Do not treat ordinary navigator access as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M743-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getBattery`.
- Add an inert fixture that calls `navigator.getBattery` and does not use the result for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover battery events unless those names are added, and do not cover indirect paths.

M743-01 does not authorize checker or test edits, battery-status access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getBattery` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no getBattery-specific direct guard. Battery events were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, battery, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M743-01 remains owner-gated.

**Unit 743 result:** a distinct `getBattery` boundary is documented. Do not implement M743-01 without owner approval.
