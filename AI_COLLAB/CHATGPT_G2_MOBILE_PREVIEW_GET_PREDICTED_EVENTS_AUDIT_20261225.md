# Unit 523 — getPredictedEvents boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `getPredictedEvents`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize predicted pointer events.

`event.getPredictedEvents()` returns pointer events the browser expects after this one. U467 covered `getCoalescedEvents`, which returns events that were merged into the current one. Predicted events are future guesses. The preview does not read either list.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`getPredictedEvents` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getPredictedEvents` pattern.
2. The test module has no getPredictedEvents fixture. Not a test run.
3. The preview does not read predicted pointer events.
4. `SECURITY.md` does not define a predicted-events policy.

**VERIFIED:** no `getPredictedEvents` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `getPredictedEvents()` call is not covered by U467. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `getPredictedEvents`. The list can reveal where the browser thinks the pointer is going, before those events are delivered. That is a small look-ahead at the user's gesture. This preview handles ordinary input. Predicted events are not permission to look ahead of the pointer.

`getPredictedEvents` stays outside Slice 1. A future proposal must keep it separate from `getCoalescedEvents`. Do not treat U467 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M523-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getPredictedEvents`.
- Add an inert fixture that calls `getPredictedEvents` and does not call `getCoalescedEvents`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M523-01 does not authorize checker or test edits, predicted events, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getPredictedEvents` absence.
- **INFERRED:** no getPredictedEvents-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, pointer events, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M523-01 remains owner-gated.

**Unit 523 result:** a distinct `getPredictedEvents` boundary is documented. Do not implement M523-01 without owner approval.
