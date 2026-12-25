# Unit 337 — navigator.cookieEnabled boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `fbb5072642400936e4a25a3a213c27381f4e5942`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use cookie status. `navigator.cookieEnabled` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize cookie-status reads.

`navigator.cookieEnabled` lets script query whether cookies are enabled. That can expose browser settings after static checks have passed. It is distinct from ordinary storage bans and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `cookieEnabled` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `cookieEnabled` pattern. The checker bans localStorage/sessionStorage. Those checks read the file text. They do not watch cookie-status queries made later.
2. The test module has no cookieEnabled fixture. Not a test run.
3. The preview script does not access `navigator.cookieEnabled`.
4. `SECURITY.md` does not define a cookie-status policy.

**VERIFIED:** no `navigator.cookieEnabled` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.cookieEnabled` read in inline script is not covered by a cookie-status prohibition. Existing storage bans do not cover this. No claim covers other cookie paths.

## Boundary and threat considerations

The relevant surface is `navigator.cookieEnabled`. A script can query cookie availability. The preview's safety argument depends on no unexpected setting queries beyond the current page session.

Cookie status stays outside Slice 1. A future proposal must separately name which cookie queries may be used and how the no-telemetry boundary remains in force. Do not treat storage bans as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M337-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `cookieEnabled`.
- Add an inert fixture that checks for `navigator.cookieEnabled` without reading.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other cookie APIs or indirect paths.

M337-01 does not authorize checker or test edits, cookie queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `cookieEnabled` absence.
- **INFERRED:** no cookieEnabled-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, cookieEnabled, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M337-01 remains owner-gated.

**Unit 337 result:** a distinct `navigator.cookieEnabled` boundary is documented. Do not implement M337-01 without owner approval.
