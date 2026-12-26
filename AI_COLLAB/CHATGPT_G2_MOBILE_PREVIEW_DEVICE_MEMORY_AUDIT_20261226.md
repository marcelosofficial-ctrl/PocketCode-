# Unit 740 — deviceMemory boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.deviceMemory`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize device-memory access.

`navigator.deviceMemory` returns an approximate amount of device RAM in gigabytes. The preview does not read device memory.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.deviceMemory` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `deviceMemory` pattern.
2. The test module has no deviceMemory fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `deviceMemory` use.
4. `SECURITY.md` does not define a deviceMemory policy.

**VERIFIED:** no `deviceMemory` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.deviceMemory` read is not covered by existing bans. No claim covers `hardwareConcurrency` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.deviceMemory`. Script can read an approximate amount of device RAM. This preview does not read device memory. Reading device memory is not permission to fingerprint the device or to adapt behavior based on hardware.

`navigator.deviceMemory` stays outside Slice 1. A future proposal must separately name `hardwareConcurrency`. Do not treat ordinary navigator access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M740-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `deviceMemory`.
- Add an inert fixture that reads `navigator.deviceMemory` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `hardwareConcurrency` unless that name is added, and do not cover indirect paths.

M740-01 does not authorize checker or test edits, device-memory access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `deviceMemory` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no deviceMemory-specific direct guard. `hardwareConcurrency` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, memory, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M740-01 remains owner-gated.

**Unit 740 result:** a distinct `deviceMemory` boundary is documented. Do not implement M740-01 without owner approval.
