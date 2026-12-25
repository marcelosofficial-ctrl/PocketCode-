# Unit 312 — navigator.usb boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `2eb4c4f4c91d9e477e046ee532cd30a8f08564b7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use WebUSB. `navigator.usb` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize USB device access.

`navigator.usb.requestDevice` lets script request connection to USB devices. That can open a hardware channel after static checks have passed. It is distinct from ordinary network bans and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `navigator.usb` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `usb` or `requestDevice` pattern for WebUSB. The checker bans network APIs. Those checks read the file text. They do not watch hardware requests made later.
2. The test module has no usb fixture. Not a test run.
3. The preview script does not access `navigator.usb`.
4. `SECURITY.md` does not define a USB policy.

**VERIFIED:** no `navigator.usb` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.usb.requestDevice(...)` call in inline script is not covered by a USB prohibition. The existing network bans can still fail if those names appear in the source text. No claim covers other hardware paths.

## Boundary and threat considerations

The relevant surface is `navigator.usb.requestDevice` and subsequent transfers. A script can claim and communicate with USB devices. The preview's safety argument depends on no hardware access beyond the current page session.

WebUSB stays outside Slice 1. A future proposal must separately name which devices may be accessed and how the no-telemetry boundary remains in force. Do not treat network bans as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M312-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `usb` or WebUSB `requestDevice`.
- Add an inert fixture that checks for `navigator.usb` without requesting a device.
- Keep a positive control that the existing file-picker code remains allowed.
- State that lexical checks do not cover other hardware APIs or indirect paths.

M312-01 does not authorize checker or test edits, USB access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.usb` absence.
- **INFERRED:** no USB-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, USB, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M312-01 remains owner-gated.

**Unit 312 result:** a distinct `navigator.usb` boundary is documented. Do not implement M312-01 without owner approval.
