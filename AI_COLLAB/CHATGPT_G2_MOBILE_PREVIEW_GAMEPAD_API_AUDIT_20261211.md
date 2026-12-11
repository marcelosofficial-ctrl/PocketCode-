# Unit 220 — mobile-preview Gamepad API audit

**Date:** 2026-12-11  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `cea26d9111f8eebfd1e86af7f2b55503142b3cf2`  
**Scope:** direct Gamepad API controller input/event access and standardized GamepadHapticActuator output. Static source/test and official-spec review only; no controller was connected, polled or actuated.

## Scope and separation

This is a distinct external-controller capability. U213 covered Bluetooth/USB/Serial/HID transport APIs, not the browser's Gamepad abstraction. U219 covered `navigator.vibrate()` on the device, and explicitly excluded gamepad rumble. This audit includes controller state and controller-specific haptics, without repeating either earlier scope.

Bounded direct surface:
- `navigator.getGamepads()`;
- `gamepadconnected` / `gamepaddisconnected` event listeners and corresponding window handler attributes;
- direct reads of controller `id`, `index`, `connected`, `timestamp`, `axes`, `buttons` and `touches`;
- standardized `Gamepad.vibrationActuator.playEffect()` and `reset()`.

It does not claim coverage of aliases, computed properties, indirect invocation, legacy/non-standard `hapticActuators[].pulse()`, WebXR controller input/haptics, native APIs, device pairing, or Permissions-Policy header/iframe configuration. Those are separate boundaries.

## Exact source pins

All four repository files were fetched at reviewed HEAD `cea26d9111f8eebfd1e86af7f2b55503142b3cf2`:

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | `FORBIDDEN_SCRIPT` and inline-script scan |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 252 statically counted test methods; API-token/fixture search |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224-line static intake preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | current security policy |

## Verified repository observations

1. The checker's `FORBIDDEN_SCRIPT` tuple (lines 17–28) has no Gamepad API, `getGamepads`, gamepad event, or actuator predicate. It is applied to extracted inline-script text (lines 149–155).
2. The focused test file has 252 statically counted `test_*` methods, but no Gamepad API, `getGamepads`, gamepad event, `GamepadHapticActuator`, or `playEffect` token and no Gamepad-specific mutation fixture. This is a static count, not a test execution.
3. The 224-line preview contains none of the scoped API or event tokens. Its current behavior remains the explicit intake workflow.
4. `SECURITY.md` has no controller-input, controller-identification, or gamepad-haptic side-effect policy.
5. U219's audit explicitly excluded gamepad rumble. This is a separate API family with input exposure as well as controller actuator output.

## Finding — direct Gamepad access is outside explicit checker coverage

**VERIFIED:** no dedicated Gamepad API predicate or focused fixture exists in the pinned checker/tests; the pinned preview does not use it.

**INFERRED:** direct inline-script source mutations that poll controller state, listen for connection events, or call the standardized actuator methods are not rejected by a Gamepad-specific checker predicate. This does not prove a browser will expose a connected controller or that a haptic effect will be supported.

The capability is broader than haptics:

- The W3C Gamepad Working Draft dated 19 November 2026 defines a low-level interface for controller input and output. Button/axis/touch state and controller identity can be exposed to page script; the API can therefore observe physical controller interaction and device characteristics.
- The specification includes a fingerprinting mitigation: before a gamepad user gesture has been observed, `navigator.getGamepads()` returns an empty list. User-agent implementations may also normalize exposed button/axis capabilities. A user gesture here means interaction with the controller, not a generic page click.
- The `gamepad` Permissions Policy feature controls access to `getGamepads()` and connection events; its specified default allowlist is `*`. A policy can block use, but this is not a universal permission prompt or a guarantee that the deployed origin currently restricts it.
- `GamepadHapticActuator.playEffect()` can command controller rumble; `reset()` requests stopping an active effect. The specification requires active haptic effects to stop when the document becomes hidden. MDN marks `playEffect()` as limited availability / not Baseline, so support is not uniform even where the broader Gamepad API is available.

These are meaningful browser controls, not a static checker guard. No connected controller, device identity, button/axis sample, policy configuration, or haptic output is asserted for PocketCode.

## M220-01 — bounded regression proposal (owner-gated)

If Slice 1 must remain independent of external-controller input/output, consider inert source-only fixtures for:

- `navigator.getGamepads()`;
- `gamepadconnected` and `gamepaddisconnected` listener/handler registration;
- direct reads from `Gamepad.axes`, `buttons`, `touches` and `id`;
- `vibrationActuator.playEffect(...)` and `vibrationActuator.reset()`.

Assert rejection through source-text analysis only. Keep the unmodified preview and ordinary local UI handlers as positive controls. Do not connect/pair a controller, poll real input, read a device identifier, call an actuator method, or run browser/device tests. Keep patterns API-specific; do not reject generic occurrences of “game” or “pad.” Aliases/computed/indirect forms, legacy haptic APIs, WebXR, and deployment Permissions Policy remain outside this proposal.

**Owner gate:** M220-01 is a proposal only. It does not authorize checker/test edits, controller access, haptic output, device pairing, browser/device validation, policy/deployment changes, native integrations, or runtime/provider/host/storage/transport/origin selection.

## Evidence and limits

- **VERIFIED:** exact source pins; no scoped checker guard, focused fixture or current-preview use; 252 static test-method count; U219 explicitly excluded gamepad rumble.
- **INFERRED:** direct scoped API use is outside Gamepad-specific checker coverage.
- **UNKNOWN:** target browser/controller support, actual connected devices, current origin Permissions Policy and user-agent exposure behavior.
- **NOT RUN:** checker, Python tests, CI, browser, gamepad enumeration/events/input, controller identification, haptic actuator, physical device or runtime validation.
- **UNCHANGED:** no source/test/preview/SECURITY/deployment edits; no spend, account, provider workload or external submission.
- **OWNER GATE:** M220-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 220 result:** direct Gamepad controller input/events and optional controller haptics are a distinct, currently unused browser capability with no explicit checker/test guard. Next: U221 — refresh live queue and inspect another genuinely separate, unreviewed boundary.

## Public technical references

- W3C, [Gamepad — Working Draft, 19 November 2026](https://www.w3.org/TR/2026/WD-gamepad-20261119/) (input model, gesture/fingerprinting mitigation, actuator lifecycle and Permissions Policy; accessed 2026-12-11).
- MDN, [Using the Gamepad API](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad_API/Using_the_Gamepad_API), [GamepadHapticActuator.playEffect()](https://developer.mozilla.org/en-US/docs/Web/API/GamepadHapticActuator/playEffect), and [Permissions-Policy: gamepad](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/gamepad) (accessed 2026-12-11).
