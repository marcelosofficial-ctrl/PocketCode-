# Unit 430 — requestPointerLock boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `requestPointerLock`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize pointer-lock requests.

`element.requestPointerLock()` requests that the pointer be locked to the element. It is the request side of the Pointer Lock API. Distinct from U419 `pointerLockElement` (the read). Older non-sequential files exist under other unit numbers; this is the sequential unit. The checker's bans do not name this method.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`requestPointerLock` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `requestPointerLock` pattern.
2. The test module has no requestPointerLock fixture. Not a test run.
3. The preview does not request pointer lock. Controls remain ordinary buttons and textareas.
4. `SECURITY.md` does not define a pointer-lock request policy.

**VERIFIED:** no requestPointerLock guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `element.requestPointerLock()` call in inline script is not covered by existing bans or by U419. No claim covers `exitPointerLock`.

## Boundary and threat considerations

The relevant surface is requesting pointer lock. The preview is a static intake page with no need for pointer capture. A scripted request is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. Pointer lock captures raw mouse movement and is a privileged mode the intake design does not require.

requestPointerLock stays outside Slice 1. A future proposal must separately name why a pointer-lock request would be required. Do not treat U419 as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M430-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `requestPointerLock`.
- Add an inert fixture that calls `requestPointerLock` and does not read `pointerLockElement`.
- Keep a positive control that ordinary `textContent` updates remain allowed.
- State that lexical checks do not cover `exitPointerLock` unless that unit is added.

M430-01 does not authorize checker or test edits, pointer-lock requests, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `requestPointerLock` absence.
- **INFERRED:** no requestPointerLock-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M430-01 remains owner-gated.

**Unit 430 result:** a distinct `requestPointerLock` boundary is documented. Do not implement M430-01 without owner approval.
