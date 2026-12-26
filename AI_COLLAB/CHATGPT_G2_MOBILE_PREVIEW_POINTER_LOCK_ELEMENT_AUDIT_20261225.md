# Unit 419 — pointerLockElement boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `pointerLockElement`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize pointer-lock queries or requests.

`document.pointerLockElement` is a read-only property returning the element currently under pointer lock, or null. It is part of the Pointer Lock API. Distinct from U418 `fullscreenElement`. The checker's bans do not name this property. `requestPointerLock` and `exitPointerLock` were not this unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`pointerLockElement` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `pointerLockElement` pattern.
2. The test module has no pointerLockElement fixture. Not a test run.
3. The preview does not query pointer-lock state. Controls remain ordinary buttons and textareas.
4. `SECURITY.md` does not define a pointer-lock policy.

**VERIFIED:** no pointerLockElement guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.pointerLockElement` read in inline script is not covered by existing bans. No claim covers `requestPointerLock` or `exitPointerLock`.

## Boundary and threat considerations

The relevant surface is reading the current pointer-locked element. The preview is a static intake page with no need for pointer lock. A scripted read is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. Pointer lock captures raw mouse movement and is a privileged mode the intake design does not require.

pointerLockElement stays outside Slice 1. A future proposal must separately name why pointer-lock status would be required. Do not treat absence of other document properties as this one.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M419-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `pointerLockElement`.
- Add an inert fixture that reads `document.pointerLockElement` and does not call other banned APIs.
- Keep a positive control that ordinary `textContent` updates remain allowed.
- State that lexical checks do not cover `requestPointerLock` unless that unit is added.

M419-01 does not authorize checker or test edits, pointer-lock queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `pointerLockElement` absence.
- **INFERRED:** no pointerLockElement-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M419-01 remains owner-gated.

**Unit 419 result:** a distinct `pointerLockElement` boundary is documented. Do not implement M419-01 without owner approval.
