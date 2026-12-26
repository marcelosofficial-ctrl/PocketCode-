# Unit 584 — cancelAnimationFrame boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `cancelAnimationFrame`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize cancelling a frame callback.

`cancelAnimationFrame(id)` drops a callback that `requestAnimationFrame` scheduled. U574 covered `requestAnimationFrame`. This function is the cancel. The preview does not schedule or cancel a frame callback.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`cancelAnimationFrame` was re-scanned across those bytes on 2026-12-26. Numbers U578–U583 were left unused because the previous handoff had queued other names.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `cancelAnimationFrame` pattern.
2. The test module has no cancelAnimationFrame fixture. Not a test run.
3. The preview does not call `cancelAnimationFrame`.
4. `SECURITY.md` does not define a frame-cancel policy.

**VERIFIED:** no `cancelAnimationFrame` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `cancelAnimationFrame` call is not covered by U574. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `cancelAnimationFrame`. A later script can drop a paint callback that another part of the page scheduled, including one that was about to restore the boundary text. This preview does not use frame callbacks. Cancelling a frame is not permission to stop a paint that the page did not schedule.

`cancelAnimationFrame` stays outside Slice 1. A future proposal must keep it separate from `requestAnimationFrame`. Do not treat U574 as this function.

Upstream specification and browser support were **NOT RESEARCHED**.

## M584-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `cancelAnimationFrame`.
- Add an inert fixture that calls `cancelAnimationFrame` and does not call `requestAnimationFrame`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M584-01 does not authorize checker or test edits, frame cancellation, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `cancelAnimationFrame` absence.
- **INFERRED:** no cancelAnimationFrame-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, frames, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M584-01 remains owner-gated.

**Unit 584 result:** a distinct `cancelAnimationFrame` boundary is documented. Do not implement M584-01 without owner approval.
