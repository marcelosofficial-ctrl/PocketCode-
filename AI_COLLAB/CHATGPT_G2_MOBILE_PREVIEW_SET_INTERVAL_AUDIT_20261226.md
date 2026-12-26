# Unit 708 — setInterval boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `setInterval`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a repeating timer.

`setInterval(callback, delay)` schedules a function to run repeatedly. U707 covered `setTimeout` (one-shot). This method repeats. The preview does not schedule one.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`setInterval` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `setInterval` pattern.
2. The test module has no setInterval fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `setInterval` call.
4. `SECURITY.md` does not define a setInterval policy.

**VERIFIED:** no `setInterval` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `setInterval(callback, delay)` call is not covered by U707. No claim covers `clearInterval` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `setInterval`. Script can run logic repeatedly without a user event. This preview does not poll. A repeating timer is not permission to execute the draft or to sample it continuously.

`setInterval` stays outside Slice 1. A future proposal must separately name `clearInterval`. Do not treat U707 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M708-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `setInterval`.
- Add an inert fixture that calls `setInterval` and does not call `setTimeout`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `clearInterval` unless that name is added, and do not cover indirect paths.

M708-01 does not authorize checker or test edits, timers, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `setInterval` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no setInterval-specific direct guard. `clearInterval` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, timer, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M708-01 remains owner-gated.

**Unit 708 result:** a distinct `setInterval` boundary is documented. Do not implement M708-01 without owner approval.
