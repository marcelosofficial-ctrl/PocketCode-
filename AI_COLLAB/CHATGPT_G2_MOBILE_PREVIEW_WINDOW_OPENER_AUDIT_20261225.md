# Unit 353 — window.opener boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `43448a5c32396c67cc253d1128abf38fb2560141`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the opener. `window.opener` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize opener reads or writes. Note: window.open was audited as U281; window.name was audited as U351.

`window.opener` lets script access the window that opened the current context. That can enable cross-window communication after static checks have passed. It is distinct from window.open and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `opener` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `opener` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch opener operations made later.
2. The test module has no opener fixture. Not a test run.
3. The preview script does not access `window.opener`.
4. `SECURITY.md` does not define an opener policy.

**VERIFIED:** no `window.opener` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.opener` read or assignment in inline script is not covered by an opener prohibition. The U281 and U351 audits do not cover this. No claim covers other cross-window paths.

## Boundary and threat considerations

The relevant surface is `window.opener`. A script can access or clear the opening window. The preview's safety argument depends on no unexpected cross-window access beyond the current page session.

Opener stays outside Slice 1. A future proposal must separately name which opener operations may be used and how the no-telemetry boundary remains in force. Do not treat window.open as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M353-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `opener`.
- Add an inert fixture that checks for `window.opener` without reading or writing.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other cross-window APIs or indirect paths.

M353-01 does not authorize checker or test edits, opener operations, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `opener` absence.
- **INFERRED:** no opener-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, opener, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M353-01 remains owner-gated.

**Unit 353 result:** a distinct `window.opener` boundary is documented. Do not implement M353-01 without owner approval.
