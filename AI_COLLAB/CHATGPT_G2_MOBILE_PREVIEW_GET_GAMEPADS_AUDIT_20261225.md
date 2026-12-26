# Unit 569 — getGamepads boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `getGamepads`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize the Gamepad API.

`navigator.getGamepads()` returns the connected gamepads, including buttons and axes. An older HID file is not this method. The preview does not read a controller.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`getGamepads` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getGamepads` pattern.
2. The test module has no getGamepads fixture. Not a test run.
3. The preview does not call `navigator.getGamepads`.
4. `SECURITY.md` does not define a gamepad policy.

**VERIFIED:** no `getGamepads` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `navigator.getGamepads()` call is not covered by an HID audit file. No claim covers `gamepadconnected`, which was not this method, or indirect paths.

## Boundary and threat considerations

The relevant surface is `getGamepads`. A connected controller can move a cursor or press buttons without touching the screen. The preview is a textarea and a boundary. A gamepad is not permission to read a controller.

`getGamepads` stays outside Slice 1. A future proposal must separately name gamepad events. Do not treat an HID audit as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M569-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getGamepads`.
- Add an inert fixture that calls `navigator.getGamepads` and does not name `hid`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `gamepadconnected` unless that name is added, and do not cover indirect paths.

M569-01 does not authorize checker or test edits, gamepads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getGamepads` absence.
- **INFERRED:** no getGamepads-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, gamepad, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M569-01 remains owner-gated.

**Unit 569 result:** a distinct `getGamepads` boundary is documented. Do not implement M569-01 without owner approval.
