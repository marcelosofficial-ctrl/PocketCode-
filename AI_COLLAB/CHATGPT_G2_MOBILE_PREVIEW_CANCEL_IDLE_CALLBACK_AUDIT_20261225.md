# Unit 643 — cancelIdleCallback boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `cancelIdleCallback`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize cancelling an idle callback.

`cancelIdleCallback(id)` drops a callback that `requestIdleCallback` scheduled. A `requestIdleCallback` file already exists and is not this function. U584 covered `cancelAnimationFrame`. This function is the idle cancel. The preview does not cancel an idle callback.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`cancelIdleCallback` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `cancelIdleCallback` pattern.
2. The test module has no cancelIdleCallback fixture. Not a test run.
3. The preview does not call `cancelIdleCallback`.
4. `SECURITY.md` does not define an idle-cancel policy.

**VERIFIED:** no `cancelIdleCallback` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `cancelIdleCallback` call is not covered by a `requestIdleCallback` audit that does not spell this name. No claim covers U584 as this function, or indirect paths.

## Boundary and threat considerations

The relevant surface is `cancelIdleCallback`. A later script can drop work that was waiting for an idle slot, including work that was about to restore the boundary text. This preview does not schedule idle work. Cancelling an idle callback is not permission to stop one.

`cancelIdleCallback` stays outside Slice 1. A future proposal must keep it separate from `requestIdleCallback` and from `cancelAnimationFrame`. Do not treat U584 as this function.

Upstream specification and browser support were **NOT RESEARCHED**.

## M643-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `cancelIdleCallback`.
- Add an inert fixture that calls `cancelIdleCallback` and does not call `requestIdleCallback` or `cancelAnimationFrame`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M643-01 does not authorize checker or test edits, idle cancellation, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `cancelIdleCallback` absence.
- **INFERRED:** no cancelIdleCallback-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, idle callbacks, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M643-01 remains owner-gated.

**Unit 643 result:** a distinct `cancelIdleCallback` boundary is documented. Do not implement M643-01 without owner approval.
