# Unit 328 — document.requestPointerLock boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `76963111609529f681ac502b0a7871eff02fba94`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Pointer Lock API. `document.requestPointerLock` (or `Element.requestPointerLock`) is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize pointer locks.

`element.requestPointerLock` lets script capture the mouse pointer. That can change input control after static checks have passed. It is distinct from ordinary mouse events and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `requestPointerLock` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `requestPointerLock` or `pointerLock` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch pointer-lock requests made later.
2. The test module has no pointer-lock fixture. Not a test run.
3. The preview script does not call `requestPointerLock` or read `pointerLockElement`.
4. `SECURITY.md` does not define a pointer-lock policy.

**VERIFIED:** no `requestPointerLock` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `element.requestPointerLock(...)` call in inline script is not covered by a pointer-lock prohibition. Existing mouse events do not cover this. No claim covers other pointer paths.

## Boundary and threat considerations

The relevant surface is `Element.requestPointerLock` and `document.pointerLockElement`. A script can capture the pointer. The preview's safety argument depends on no unexpected input capture beyond the current page session.

Pointer Lock stays outside Slice 1. A future proposal must separately name which locks may be requested and how the no-telemetry boundary remains in force. Do not treat ordinary mouse events as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M328-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `requestPointerLock` or `pointerLockElement`.
- Add an inert fixture that checks for `requestPointerLock` without locking the pointer.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other pointer APIs or indirect paths.

M328-01 does not authorize checker or test edits, pointer locks, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `requestPointerLock` absence.
- **INFERRED:** no pointer-lock-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, pointer lock, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M328-01 remains owner-gated.

**Unit 328 result:** a distinct `requestPointerLock` boundary is documented. Do not implement M328-01 without owner approval.
