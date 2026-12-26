# Unit 374 — document.implementation boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `71ac5ef248944a30867766c6cef3e56af40dd263`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the DOM implementation. `document.implementation` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize implementation access.

`document.implementation` lets script access the DOM implementation object. That can enable advanced DOM creation after static checks have passed. It is distinct from ordinary element queries and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `implementation` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `implementation` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch implementation access made later.
2. The test module has no implementation fixture. Not a test run.
3. The preview script does not access `document.implementation`.
4. `SECURITY.md` does not define an implementation policy.

**VERIFIED:** no `document.implementation` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.implementation` access in inline script is not covered by an implementation prohibition. Existing element queries do not cover this. No claim covers other DOM paths.

## Boundary and threat considerations

The relevant surface is `document.implementation`. A script can access the DOM implementation. The preview's safety argument depends on no unexpected implementation access beyond the current page session.

Implementation stays outside Slice 1. A future proposal must separately name which implementation operations may be used and how the no-telemetry boundary remains in force. Do not treat ordinary queries as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M374-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `implementation`.
- Add an inert fixture that checks for `document.implementation` without accessing.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other DOM APIs or indirect paths.

M374-01 does not authorize checker or test edits, implementation access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `implementation` absence.
- **INFERRED:** no implementation-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, implementation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M374-01 remains owner-gated.

**Unit 374 result:** a distinct `document.implementation` boundary is documented. Do not implement M374-01 without owner approval.
