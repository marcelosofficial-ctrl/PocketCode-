# Unit 518 — navigator.vibrate boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `navigator.vibrate`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize vibration.

`navigator.vibrate(pattern)` pulses the device motor. U514 covered `getBattery`, which reads power state. Vibration is an output, not a reading. The preview does not buzz the phone.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.vibrate` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `vibrate` pattern.
2. The test module has no vibrate fixture. Not a test run.
3. The preview does not call `navigator.vibrate`.
4. `SECURITY.md` does not define a vibration policy.

**VERIFIED:** no `vibrate` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `navigator.vibrate` call is not covered by U514. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.vibrate`. A pattern can signal without changing the screen. It can also run in a loop if called again. This preview shows status only in the page. Vibration is not permission to use the phone's motor.

`navigator.vibrate` stays outside Slice 1. A future proposal must separately name the pattern and when it may run. Do not treat U514 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M518-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `navigator.vibrate`.
- Add an inert fixture that calls `navigator.vibrate` and does not call `getBattery`.
- Keep a positive control that the current in-page status text remains allowed.
- State that lexical checks do not cover indirect paths.

M518-01 does not authorize checker or test edits, vibration, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `vibrate` absence.
- **INFERRED:** no vibrate-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, vibration, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M518-01 remains owner-gated.

**Unit 518 result:** a distinct `navigator.vibrate` boundary is documented. Do not implement M518-01 without owner approval.
