# Unit 446 — pointerlockerror boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not listen for `pointerlockerror`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a pointer-lock error listener.

`pointerlockerror` fires when a pointer-lock request fails. U443 is `pointerlockchange`. U430 is the request. The error event is a different name.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`pointerlockerror` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `pointerlockerror` pattern.
2. The test module has no pointerlockerror fixture. Not a test run.
3. The preview does not listen for `pointerlockerror`.
4. `SECURITY.md` does not define a pointer-lock error policy.

**VERIFIED:** no `pointerlockerror` guard, fixture, preview listener, or SECURITY policy was found.

**INFERRED:** a future `pointerlockerror` listener is not covered by U443 or U430. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is the `pointerlockerror` listener. It runs when the browser refuses to capture the cursor. A handler can retry. This preview does not request pointer lock, so it has no failure to handle. An error listener is not permission to capture the cursor.

`pointerlockerror` stays outside Slice 1. A future proposal must separately name what the handler may do. Do not treat U443 as this event.

Upstream specification and browser support were **NOT RESEARCHED**.

## M446-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `pointerlockerror`.
- Add an inert fixture that listens for `pointerlockerror` and does not listen for `pointerlockchange` or call `requestPointerLock`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M446-01 does not authorize checker or test edits, pointer lock, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `pointerlockerror` absence.
- **INFERRED:** no pointerlockerror-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, pointer, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M446-01 remains owner-gated.

**Unit 446 result:** a distinct `pointerlockerror` boundary is documented. Do not implement M446-01 without owner approval.
