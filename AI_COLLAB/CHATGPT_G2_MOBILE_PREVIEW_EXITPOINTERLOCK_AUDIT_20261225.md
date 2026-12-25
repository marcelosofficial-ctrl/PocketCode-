# Unit 332 — document.exitPointerLock boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `1ff989868592892d3d88c8b53d5dd3ff2f743968`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use pointer-lock exit. `document.exitPointerLock` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize pointer-lock exits. Note: requestPointerLock was audited as U328.

`document.exitPointerLock` lets script release a captured pointer. That can affect input control after static checks have passed. It is distinct from ordinary mouse events and from the request path.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `exitPointerLock` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `exitPointerLock` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch exit calls made later.
2. The test module has no exitPointerLock fixture. Not a test run.
3. The preview script does not call `exitPointerLock`.
4. `SECURITY.md` does not define a pointer-lock-exit policy.

**VERIFIED:** no `exitPointerLock` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.exitPointerLock()` call in inline script is not covered by an exit prohibition. Existing mouse events and the U328 request audit do not cover this. No claim covers other pointer paths.

## Boundary and threat considerations

The relevant surface is `document.exitPointerLock`. A script can release a locked pointer. The preview's safety argument depends on no unexpected pointer-state changes beyond the current page session.

Pointer-lock exit stays outside Slice 1. A future proposal must separately name which exits may be used and how the no-telemetry boundary remains in force. Do not treat the request audit as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M332-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `exitPointerLock`.
- Add an inert fixture that checks for `exitPointerLock` without exiting.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other pointer APIs or indirect paths.

M332-01 does not authorize checker or test edits, pointer exits, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `exitPointerLock` absence.
- **INFERRED:** no exitPointerLock-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, exitPointerLock, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M332-01 remains owner-gated.

**Unit 332 result:** a distinct `exitPointerLock` boundary is documented. Do not implement M332-01 without owner approval.
