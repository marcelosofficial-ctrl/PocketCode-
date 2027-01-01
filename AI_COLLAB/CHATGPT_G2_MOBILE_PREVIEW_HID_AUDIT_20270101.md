# Unit 1019 — navigator.hid boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use WebHID. `navigator.hid` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize HID access.

`navigator.hid.requestDevice` lets script request Human Interface Devices. That can open a device connection after static checks have passed. It is distinct from USB, Bluetooth, and Serial.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `navigator.hid` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `hid` pattern. The checker bans network APIs. Those checks read the file text. They do not watch HID requests made later.
2. The test module has no hid fixture. Not a test run.
3. The preview script does not access `navigator.hid`.
4. `SECURITY.md` does not define an HID policy.

**VERIFIED:** no `navigator.hid` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.hid.requestDevice(...)` call in inline script is not covered by an HID prohibition. The existing network bans can still fail if those names appear. No claim covers USB, Bluetooth, or Serial.

## Boundary and threat considerations

The relevant surface is `navigator.hid.requestDevice`. A script can claim and communicate with HID devices. The preview's safety argument depends on no external device access beyond the current page.

WebHID stays outside Slice 1. A future proposal must separately name which devices may be accessed and how the no-device boundary remains in force. Do not treat the network bans as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1019-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `navigator.hid`.
- Add an inert fixture that checks for `navigator.hid` without requesting a device.
- Keep a positive control that the existing network bans remain in force.
- State that lexical checks do not cover USB, Bluetooth, or Serial.

M1019-01 does not authorize checker or test edits, HID, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.hid` absence.
- **INFERRED:** no HID-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, HID, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1019-01 remains owner-gated.

**Unit 1019 result:** a distinct `navigator.hid` boundary is documented. Do not implement M1019-01 without owner approval.
