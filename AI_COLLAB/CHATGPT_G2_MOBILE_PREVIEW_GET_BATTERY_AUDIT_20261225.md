# Unit 514 — getBattery boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `getBattery`. `navigator.getBattery` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a battery read.

`navigator.getBattery()` returns a `BatteryManager` with charging state and level. It can also fire events as those values change. U488 covered `hardwareConcurrency`, which is a CPU count. This method is the battery. `deviceMemory` was not this method.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.getBattery` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getBattery` pattern.
2. The test module has no getBattery fixture. Not a test run.
3. The preview does not read the battery.
4. `SECURITY.md` does not define a battery policy.

**VERIFIED:** no `getBattery` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `navigator.getBattery()` call is not covered by U488. No claim covers `deviceMemory` as this method, or indirect paths.

## Boundary and threat considerations

The relevant surface is `getBattery` and the manager it returns. Level and charging state are a fingerprint and a sensor. Events can keep reporting after the first call. This preview does not need the battery to list files. A battery read is not permission to watch the phone's power state.

`getBattery` stays outside Slice 1. A future proposal must separately name the events on `BatteryManager`. Do not treat U488 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M514-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getBattery`.
- Add an inert fixture that calls `navigator.getBattery` and does not read `hardwareConcurrency`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover battery events unless those names are added, and do not cover indirect paths.

M514-01 does not authorize checker or test edits, battery access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getBattery` absence.
- **INFERRED:** no getBattery-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, battery, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M514-01 remains owner-gated.

**Unit 514 result:** a distinct `getBattery` boundary is documented. Do not implement M514-01 without owner approval.
