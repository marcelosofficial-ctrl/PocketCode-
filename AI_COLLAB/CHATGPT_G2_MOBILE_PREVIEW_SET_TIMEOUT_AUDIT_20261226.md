# Unit 707 — setTimeout boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `setTimeout`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a deferred timer.

`setTimeout(callback, delay)` schedules a function to run after a delay. U278 covered `requestIdleCallback`; U384 covered `requestAnimationFrame`. This method is a timer. The preview does not schedule one.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`setTimeout` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `setTimeout` pattern.
2. The test module has no setTimeout fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `setTimeout` call.
4. `SECURITY.md` does not define a setTimeout policy.

**VERIFIED:** no `setTimeout` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `setTimeout(callback, delay)` call is not covered by U278 or U384. No claim covers `setInterval` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `setTimeout`. Script can run logic later without a user event after the page has loaded. This preview does not defer work. A timer is not permission to execute the draft or to sample it after the user stops typing.

`setTimeout` stays outside Slice 1. A future proposal must separately name `setInterval`. Do not treat U278 or U384 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M707-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `setTimeout`.
- Add an inert fixture that calls `setTimeout` and does not call `requestIdleCallback` or `requestAnimationFrame`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `setInterval` unless that name is added, and do not cover indirect paths.

M707-01 does not authorize checker or test edits, timers, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `setTimeout` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no setTimeout-specific direct guard. `setInterval` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, timer, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M707-01 remains owner-gated.

**Unit 707 result:** a distinct `setTimeout` boundary is documented. Do not implement M707-01 without owner approval.
