# Unit 213 — mobile-preview local peripheral access audit

**Date:** 2026-12-11  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed branch HEAD:** `0860ff2d1b1fbeae39d5999581f44b769a0d622b`  
**Disposition:** exact-head static source/test inventory plus official API documentation review. No checker/test edits, device chooser, permission prompt, hardware connection, browser/device test or external action.

## Scope and prior-work separation

This pass examines browser APIs that let page script enumerate previously authorized peripherals or request access to local hardware: Web Bluetooth, WebUSB, Web Serial and WebHID. This is distinct from U212's camera/microphone/screen media acquisition, U211 inbound cross-context messaging, U210 geolocation, U209 clipboard writes, and messaging/navigation/network egress. It does not assume the user has connected a device or granted a site permission.

Bounded methods:
- `navigator.bluetooth.requestDevice()` / `getDevices()`;
- `navigator.usb.requestDevice()` / `getDevices()`;
- `navigator.serial.requestPort()` / `getPorts()`;
- `navigator.hid.requestDevice()` / `getDevices()`.

No NFC, gamepad, sensor, battery, vibration or wake-lock review is claimed here.

## Exact source pins

| File | Blob SHA |
|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` |

Focused test file: 252 statically counted `test_*` methods; this is not a test execution.

## Verified source observations

1. The checker's `FORBIDDEN_SCRIPT` tuple (lines 17–26; applied to extracted inline scripts at line 153) contains no Bluetooth, USB, Serial or HID capability guard. Existing patterns cover selected network, persistence, worker, dynamic-code, file-read, clipboard-read and markup APIs.
2. The focused tests contain no Web Bluetooth, WebUSB, Web Serial or WebHID references or source-mutation fixtures.
3. The current preview contains no `navigator.bluetooth`, `navigator.usb`, `navigator.serial` or `navigator.hid` references. It remains a local intake-only page.
4. `SECURITY.md` specifies future execution isolation, network restriction, resource limits and minimization, but no browser-preview peripheral-access policy.

## Finding — local peripheral access is outside explicit checker coverage

**VERIFIED:** no dedicated guard or focused fixture exists for these four API families in the pinned checker/tests; the pinned preview does not use them.

**INFERRED:** source mutations calling the listed methods are not rejected by a peripheral-specific rule. These APIs can expose peripheral metadata and, after browser controls, allow communication with selected hardware. MDN documents secure-context requirements and user-mediated chooser/permission flows for these APIs. Web Bluetooth additionally uses Permissions Policy and transient user activation; WebUSB and WebHID also require user interaction for chooser-based selection; Web Serial's `requestPort()` prompts for a selected serial device. Previously granted devices/ports can be enumerated through corresponding `getDevices()`/`getPorts()` methods, subject to browser permission and policy controls.

Browser chooser, activation, secure-context and Permissions Policy protections are meaningful controls; this audit does not claim silent permission bypass. They do not establish that a task-intake preview needs peripheral capabilities or provide an explicit static-preview contract prohibiting their use.

Official references:
- MDN, [Web Bluetooth API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Bluetooth_API) and [Bluetooth.requestDevice()](https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth/requestDevice)
- MDN, [WebUSB API](https://developer.mozilla.org/en-US/docs/Web/API/WebUSB_API) and [USB.requestDevice()](https://developer.mozilla.org/en-US/docs/Web/API/USB/requestDevice)
- MDN, [Web Serial API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Serial_API) and [Serial.requestPort()](https://developer.mozilla.org/en-US/docs/Web/API/Serial/requestPort)
- MDN, [HID interface](https://developer.mozilla.org/en-US/docs/Web/API/HID) and [HID.requestDevice()](https://developer.mozilla.org/en-US/docs/Web/API/HID/requestDevice)

## M213-01 — bounded regression proposal (owner-gated)

If Slice 1 is intended to remain independent of local peripherals, consider inert source-only mutation fixtures for the eight listed chooser/enumeration methods, with the unmodified preview as a positive control. Assert rejection by checker text analysis only. Do not invoke any API, open a chooser, request permissions, enumerate devices, connect, read, write or exchange hardware data. Keep patterns narrow and document that static regex checks are not a complete JavaScript capability sandbox; computed, aliased and indirect forms require separately authorized coverage. Do not broadly reject all `navigator` or `device` references.

**Owner gate:** M213-01 is a proposal only. It does not authorize checker/test edits, hardware interaction, browser/device tests, deployment policy changes, or runtime/provider/host/storage/transport selection.

## Evidence and limits

- **VERIFIED:** exact branch/source pins; no listed API guard, fixture or current-preview use; 252 static test-method count; relevant SECURITY scope.
- **INFERRED:** listed calls are outside explicit peripheral-specific checker coverage; browser permission/activation/policy controls still apply.
- **UNKNOWN:** browser/device support, actual connected peripherals, previously granted site permissions and deployment Permissions Policy.
- **NOT RUN:** checker, Python tests, CI, browser, permission prompts, chooser, peripheral enumeration/connection/I/O, network observation, accessibility, device, runtime, provider or host validation.
- **UNCHANGED:** no source/test/preview/SECURITY/deployment edits; no spend, account, provider workload or external submission.
- **OWNER GATE:** M213-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 213 result:** a distinct local-peripheral capability boundary is documented. Next: Unit 214 — refresh the live queue and inspect a genuinely separate, unreviewed boundary.
