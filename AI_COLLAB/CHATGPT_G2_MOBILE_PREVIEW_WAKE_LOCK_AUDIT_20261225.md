# Unit 615 — navigator.wakeLock boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.wakeLock`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a wake lock.

`navigator.wakeLock.request('screen')` asks the device to stay awake. U514 covered `getBattery`, which reads power state. This method keeps the screen on. The preview does not request a wake lock.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`wakeLock` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `wakeLock` pattern.
2. The test module has no wakeLock fixture. Not a test run.
3. The preview does not call `navigator.wakeLock.request`.
4. `SECURITY.md` does not define a wake-lock policy.

**VERIFIED:** no `wakeLock` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.wakeLock.request('screen')` call is not covered by U514. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `wakeLock`. A screen lock can keep the phone awake while the draft is open, which uses the battery. It can also keep sensitive text on the screen after the user looks away. This preview does not ask the screen to stay on. A wake lock is not permission to hold the display.

`navigator.wakeLock` stays outside Slice 1. A future proposal must separately name `getBattery`. Do not treat U514 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M615-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `wakeLock`.
- Add an inert fixture that calls `navigator.wakeLock.request` and does not call `getBattery`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M615-01 does not authorize checker or test edits, wake locks, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `wakeLock` absence.
- **INFERRED:** no wakeLock-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, wake lock, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M615-01 remains owner-gated.

**Unit 615 result:** a distinct `navigator.wakeLock` boundary is documented. Do not implement M615-01 without owner approval.
