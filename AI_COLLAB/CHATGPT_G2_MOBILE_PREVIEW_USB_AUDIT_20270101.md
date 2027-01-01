# Unit 1074 — WebUSB boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use WebUSB. `usb` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize USB access.

`navigator.usb.requestDevice` lets script talk to USB devices. That can open hardware communication after static checks have passed. It is distinct from ordinary network APIs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `usb` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `usb` pattern. The checker bans network APIs. Those checks read the file text. They do not watch USB requests made later.
2. The test module has no usb fixture. Not a test run.
3. The preview script does not access `navigator.usb`.
4. `SECURITY.md` does not define a USB policy.

**VERIFIED:** no `usb` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.usb.requestDevice(...)` call in inline script is not covered by a USB prohibition. The existing bans can still fail if those names appear. No claim covers ordinary network APIs.

## Boundary and threat considerations

The relevant surface is `usb.requestDevice`. A script can open a USB device. The preview's safety argument depends on no hardware communication beyond the current page.

WebUSB stays outside Slice 1. A future proposal must separately name which USB devices may be accessed and how the no-hardware boundary remains in force. Do not treat ordinary network APIs as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1074-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `usb`.
- Add an inert fixture that checks for `navigator.usb` without requesting a device.
- Keep a positive control that the existing network bans remain in force.
- State that lexical checks do not cover ordinary network APIs.

M1074-01 does not authorize checker or test edits, USB, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `usb` absence.
- **INFERRED:** no USB-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, USB, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1074-01 remains owner-gated.

**Unit 1074 result:** a distinct `usb` boundary is documented. Do not implement M1074-01 without owner approval.
