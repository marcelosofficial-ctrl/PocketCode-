# Unit 1000 — navigator.bluetooth boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use Web Bluetooth. `navigator.bluetooth` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize Bluetooth access.

`navigator.bluetooth.requestDevice` lets script request nearby Bluetooth devices. That can open a device connection after static checks have passed. It is distinct from ordinary network bans and from USB/Serial.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `navigator.bluetooth` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `bluetooth` pattern. The checker bans network APIs. Those checks read the file text. They do not watch Bluetooth requests made later.
2. The test module has no bluetooth fixture. Not a test run.
3. The preview script does not access `navigator.bluetooth`.
4. `SECURITY.md` does not define a Bluetooth policy.

**VERIFIED:** no `navigator.bluetooth` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.bluetooth.requestDevice(...)` call in inline script is not covered by a Bluetooth prohibition. The existing network bans can still fail if those names appear in the source text. No claim covers USB or Serial.

## Boundary and threat considerations

The relevant surface is `navigator.bluetooth.requestDevice`. A script can pair with and communicate with nearby devices. The preview's safety argument depends on no external device access beyond the current page.

Web Bluetooth stays outside Slice 1. A future proposal must separately name which devices may be accessed and how the no-device boundary remains in force. Do not treat the network bans as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1000-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `bluetooth`.
- Add an inert fixture that checks for `navigator.bluetooth` without requesting a device.
- Keep a positive control that the existing network bans remain in force.
- State that lexical checks do not cover USB or Serial.

M1000-01 does not authorize checker or test edits, Bluetooth, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.bluetooth` absence.
- **INFERRED:** no Bluetooth-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, Bluetooth, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1000-01 remains owner-gated.

**Unit 1000 result:** a distinct `navigator.bluetooth` boundary is documented. Do not implement M1000-01 without owner approval.
