# Unit 443 — pointerlockchange boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not listen for `pointerlockchange`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a pointer-lock change listener.

`pointerlockchange` fires when the pointer lock is acquired or released. U430 is the request. U436 is the exit. U419 is the element that holds the lock. The event name matches none of those.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`pointerlockchange` was re-scanned across those bytes on 2026-12-25. `pointerlockerror` was not this event.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `pointerlockchange` pattern.
2. The test module has no pointerlockchange fixture. Not a test run.
3. The preview does not add a `pointerlockchange` listener.
4. `SECURITY.md` does not define a pointer-lock-change policy.

**VERIFIED:** no `pointerlockchange` guard, fixture, preview listener, or SECURITY policy was found.

**INFERRED:** a future `document.addEventListener("pointerlockchange", ...)` call is not covered by U419, U430, or U436. No claim covers `pointerlockerror`, which was not this event, or indirect paths.

## Boundary and threat considerations

The relevant surface is the `pointerlockchange` listener. It runs when the cursor is captured or released, including when the user presses Esc. The handler can then read `pointerLockElement` or start reading movement deltas. This preview does not capture the pointer. A change listener is not permission to track the cursor.

`pointerlockchange` stays outside Slice 1. A future proposal must separately name what the handler may do. Do not treat U430 or U436 as this event.

Upstream specification and browser support were **NOT RESEARCHED**.

## M443-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `pointerlockchange`.
- Add an inert fixture that listens for `pointerlockchange` and does not call `requestPointerLock` or `exitPointerLock`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `pointerlockerror` unless that name is added, and do not cover indirect paths.

M443-01 does not authorize checker or test edits, pointer lock, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `pointerlockchange` absence.
- **INFERRED:** no pointerlockchange-specific direct guard. `pointerlockerror` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, pointer, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M443-01 remains owner-gated.

**Unit 443 result:** a distinct `pointerlockchange` boundary is documented. Do not implement M443-01 without owner approval.
