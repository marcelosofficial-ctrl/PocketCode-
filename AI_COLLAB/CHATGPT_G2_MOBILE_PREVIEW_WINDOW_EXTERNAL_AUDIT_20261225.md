# Unit 378 — window.external boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `459ed384cd277d7f6b1506a93686ec016d900326`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the external object. `window.external` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize external access.

`window.external` lets script access browser-specific external interfaces. That can enable host integration after static checks have passed. It is distinct from ordinary window properties and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `external` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `window.external` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch external access made later.
2. The test module has no window.external fixture. Not a test run.
3. The preview script does not access `window.external`.
4. `SECURITY.md` does not define an external policy.

**VERIFIED:** no `window.external` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.external` access in inline script is not covered by an external prohibition. Existing window properties do not cover this. No claim covers other host paths.

## Boundary and threat considerations

The relevant surface is `window.external`. A script can access external interfaces. The preview's safety argument depends on no unexpected host integration beyond the current page session.

External stays outside Slice 1. A future proposal must separately name which external operations may be used and how the no-telemetry boundary remains in force. Do not treat ordinary properties as this object.

Upstream specification and browser support were **NOT RESEARCHED**.

## M378-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `window.external`.
- Add an inert fixture that checks for `window.external` without accessing.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other host APIs or indirect paths.

M378-01 does not authorize checker or test edits, external access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `window.external` absence.
- **INFERRED:** no window.external-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, window.external, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M378-01 remains owner-gated.

**Unit 378 result:** a distinct `window.external` boundary is documented. Do not implement M378-01 without owner approval.
