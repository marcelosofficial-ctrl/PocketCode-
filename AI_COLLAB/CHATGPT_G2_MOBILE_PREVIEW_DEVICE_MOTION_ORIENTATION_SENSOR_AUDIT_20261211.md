# Unit 216 — mobile-preview device motion, orientation and sensor API audit

**Date:** 2026-12-11  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed branch HEAD:** `951abf5601a0306b0c5f45a5fc04db18533ad251`  
**Disposition:** exact-head static source/test inventory plus current official API/specification review. No sensor access, permission request, hardware interaction, browser/device test or external action.

## Scope and prior-work separation

This unit examines motion/orientation telemetry from device sensors, a separate capability family from U212 media capture, U213 Bluetooth/USB/Serial/HID, U214 notifications and U215 NFC. It covers:

- legacy `DeviceMotionEvent` and `DeviceOrientationEvent` data paths, including `devicemotion`, `deviceorientation` and `deviceorientationabsolute` listeners;
- `DeviceMotionEvent.requestPermission()` and `DeviceOrientationEvent.requestPermission()`;
- Generic Sensor API motion/orientation constructors: `Accelerometer`, `LinearAccelerationSensor`, `GravitySensor`, `Gyroscope`, `Magnetometer`, `AbsoluteOrientationSensor` and `RelativeOrientationSensor`, including `start()` and reading delivery.

Ambient-light/proximity sensors, gamepad, battery, vibration, wake lock, NFC, media capture and other hardware families are outside this bounded review. Alias/computed/indirect forms and HTML event-handler attributes are not claimed as covered.

## Exact source pins

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | `FORBIDDEN_SCRIPT` and inline-script checks |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 252 statically counted `test_*` methods; sensor-token/fixture search |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | current static intake preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | security and browser-capability policy |

The reviewed branch HEAD is a documentation-only U215 index commit after the U215 audit/checkpoint commits. All four source blobs were re-fetched at this HEAD and match the pins above.

## Verified source observations

1. The checker's `FORBIDDEN_SCRIPT` tuple at lines 17–28 contains no Device Motion/Orientation event, permission-request or Generic Sensor constructor/start guard. It is applied to extracted inline-script text at lines 149–155.
2. The focused 252-method test file contains no references to the scoped sensor interfaces/events and no sensor-specific source-mutation fixtures.
3. The current preview contains no scoped sensor/event/permission API references. Its inline script remains limited to local intake, selected-file metadata, UI events and the explicit sample-copy action.
4. `SECURITY.md` contains no motion/orientation sensor or device-sensor access policy.
5. U215 explicitly left sensors outside its Web NFC scope; this unit does not duplicate NFC, media or local-peripheral findings.

## Finding — motion/orientation sensor access is outside explicit checker coverage

**VERIFIED:** no dedicated motion/orientation or Generic Sensor guard/fixture exists in the pinned checker/tests; the pinned preview does not use these APIs.

**INFERRED:** direct inline-script source mutations registering the listed device events, requesting their optional permission, or constructing and starting the listed Generic Sensor objects are not rejected by a sensor-specific checker predicate. This does not establish that any target browser exposes the interface or will provide readings.

Browser controls are meaningful and vary by API and user agent:
- MDN documents that the legacy event interfaces are available only in secure contexts in supporting browsers. Some user agents require explicit permission; their `requestPermission()` methods require transient user activation. These methods are not implemented everywhere, and some environments may deliver events without this explicit permission method.
- The W3C Generic Sensor specification requires a secure context, a visible document, a successful focus/origin check and the applicable Permissions Policy/permission checks before exposing readings. It also identifies sensor readings as privacy-sensitive, including potential location inference, eavesdropping, keystroke inference, fingerprinting and user identification.
- The current W3C document is a Candidate Recommendation Draft, not a final Recommendation; it notes cross-engine implementation concerns and Chromium-based implementation experience. No broad browser support is assumed.

These controls reduce exposure; this audit does not claim a permission bypass, silent permission grant, background sensor stream or current-preview exposure.

## M216-01 — bounded regression proposal (owner-gated)

If Slice 1 is intended to remain independent of device-sensor telemetry, consider inert source-only checker fixtures for:
- `DeviceMotionEvent.requestPermission()` and `DeviceOrientationEvent.requestPermission(true)`;
- `addEventListener("devicemotion", ...)`, `addEventListener("deviceorientation", ...)` and `addEventListener("deviceorientationabsolute", ...)`;
- construction and `start()` of the scoped Generic Sensor interfaces listed above.

Assert rejection by source-text analysis only. Keep the unmodified preview and ordinary local UI listeners such as `click` as positive controls. Do not instantiate sensors, call `start()`, request permissions, collect readings, or test physical hardware. Keep patterns narrow; do not reject generic event listeners or ordinary use of the word "sensor". Alias/computed/indirect invocation and HTML event-handler attribute coverage remain separate tasks.

**Owner gate:** M216-01 is a proposal only. It does not authorize checker/test edits, permission prompts, sensor instantiation/readings, browser/device testing, deployment-policy changes or runtime/provider/host/storage/transport/origin selection.

## Evidence and limits

- **VERIFIED:** branch/source pins; no scoped sensor guard, fixture or current-preview use; 252 static test-method count; U215's explicit sensor exclusion.
- **INFERRED:** the scoped direct calls are outside sensor-specific checker coverage; browser access remains subject to secure-context, permissions, visibility/focus, policy and support controls.
- **UNKNOWN:** target browser/device support, hardware availability, current permission state and deployment Permissions Policy.
- **NOT RUN:** checker, Python tests, CI, browser, permission request, sensor construction/start/readings, physical device, runtime, provider or host validation.
- **UNCHANGED:** no source/test/preview/SECURITY/deployment edits; no spend, account, provider workload or external submission.
- **OWNER GATE:** M216-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 216 result:** a distinct device motion/orientation sensor capability boundary is documented. Next: Unit 217 — refresh live queue and inspect a genuinely separate, unreviewed boundary.
