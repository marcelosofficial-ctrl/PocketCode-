# Unit 1060 — BatteryManager boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use Battery Status. `BatteryManager` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize battery access.

`navigator.getBattery` lets script read charge level and charging state. That can collect device data after static checks have passed. It is distinct from ordinary navigator properties.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `BatteryManager` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getBattery` or `BatteryManager` pattern. The checker bans network APIs. Those checks read the file text. They do not watch battery requests made later.
2. The test module has no BatteryManager fixture. Not a test run.
3. The preview script does not call `navigator.getBattery`.
4. `SECURITY.md` does not define a battery policy.

**VERIFIED:** no `BatteryManager` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.getBattery()` call in inline script is not covered by a battery prohibition. The existing bans can still fail if those names appear. No claim covers other device status.

## Boundary and threat considerations

The relevant surface is `battery.level` and `battery.charging`. A script can read charge percentage. The preview's safety argument depends on no device-status data beyond the current page.

Battery status stays outside Slice 1. A future proposal must separately name which battery data may be read and how the no-telemetry boundary remains in force. Do not treat ordinary navigator properties as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1060-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getBattery`.
- Add an inert fixture that checks for `navigator.getBattery` without calling it.
- Keep a positive control that the existing navigator properties remain allowed.
- State that lexical checks do not cover other device status.

M1060-01 does not authorize checker or test edits, battery, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `BatteryManager` absence.
- **INFERRED:** no battery-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, battery, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1060-01 remains owner-gated.

**Unit 1060 result:** a distinct `BatteryManager` boundary is documented. Do not implement M1060-01 without owner approval.
