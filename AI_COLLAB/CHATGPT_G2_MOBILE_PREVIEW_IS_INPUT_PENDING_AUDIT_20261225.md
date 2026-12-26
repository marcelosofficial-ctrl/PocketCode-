# Unit 549 — isInputPending boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `isInputPending`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize an input-pending check.

`navigator.scheduling.isInputPending()` asks whether the browser has input waiting. U485 covered `scheduler.postTask`. This method is the pending-input query. The preview does not ask.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`isInputPending` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `isInputPending` pattern.
2. The test module has no isInputPending fixture. Not a test run.
3. The preview does not query pending input.
4. `SECURITY.md` does not define an input-pending policy.

**VERIFIED:** no `isInputPending` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `isInputPending()` call is not covered by U485. No claim covers `scheduler.yield`, if that unit already exists, or indirect paths.

## Boundary and threat considerations

The relevant surface is `isInputPending`. Script can learn that a click or a key is waiting before that event is delivered. It can then change the page, or keep working because nothing is waiting. This preview handles events when they arrive. A pending-input check is not permission to look ahead of the user's next action.

`isInputPending` stays outside Slice 1. A future proposal must separately name `scheduler.postTask`. Do not treat U485 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M549-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `isInputPending`.
- Add an inert fixture that calls `isInputPending` and does not call `scheduler.postTask`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other scheduler methods unless those names are added, and do not cover indirect paths.

M549-01 does not authorize checker or test edits, input-pending checks, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `isInputPending` absence.
- **INFERRED:** no isInputPending-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, scheduling, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M549-01 remains owner-gated.

**Unit 549 result:** a distinct `isInputPending` boundary is documented. Do not implement M549-01 without owner approval.
