# Unit 741 — hardwareConcurrency boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.hardwareConcurrency`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize hardware-concurrency access.

`navigator.hardwareConcurrency` returns the number of logical processors. It is distinct from U740 `deviceMemory`. The preview does not read hardware concurrency.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.hardwareConcurrency` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `hardwareConcurrency` pattern.
2. The test module has no hardwareConcurrency fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `hardwareConcurrency` use.
4. `SECURITY.md` does not define a hardwareConcurrency policy.

**VERIFIED:** no `hardwareConcurrency` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.hardwareConcurrency` read is not covered by U740 or by existing bans. No claim covers other hardware properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.hardwareConcurrency`. Script can read the number of logical processors. This preview does not read hardware concurrency. Reading hardware concurrency is not permission to fingerprint the device or to adapt behavior based on hardware.

`navigator.hardwareConcurrency` stays outside Slice 1. A future proposal must keep it separate from `deviceMemory`. Do not treat U740 or ordinary navigator access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M741-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `hardwareConcurrency`.
- Add an inert fixture that reads `navigator.hardwareConcurrency` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other hardware properties unless those names are added, and do not cover indirect paths.

M741-01 does not authorize checker or test edits, hardware-concurrency access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `hardwareConcurrency` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no hardwareConcurrency-specific direct guard. Other hardware properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, concurrency, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M741-01 remains owner-gated.

**Unit 741 result:** a distinct `hardwareConcurrency` boundary is documented. Do not implement M741-01 without owner approval.
