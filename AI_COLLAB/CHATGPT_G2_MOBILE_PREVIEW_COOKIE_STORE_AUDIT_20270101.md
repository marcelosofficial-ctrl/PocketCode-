# Unit 1033 — cookieStore boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Cookie Store API. `cookieStore` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize cookie-store access.

`cookieStore.get` and `cookieStore.set` let script read and write cookies asynchronously. That can access cookies after static checks have passed. It is distinct from the existing `document.cookie` ban.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `cookieStore` was re-scanned on 2027-01-01 and remains absent. The existing `document.cookie` ban does not cover this API.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has a pattern for `document.cookie` but none for `cookieStore`. The checker bans certain storage. Those checks read the file text. They do not watch cookie-store calls made later.
2. The test module has no cookieStore fixture. Not a test run.
3. The preview script does not access `cookieStore`.
4. `SECURITY.md` does not define a cookie-store policy.

**VERIFIED:** no `cookieStore` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `cookieStore.get(...)` call in inline script is not covered by a cookie-store prohibition. The existing document.cookie ban can still fail if that name appears. No claim covers document.cookie.

## Boundary and threat considerations

The relevant surface is `cookieStore.get` and `cookieStore.set`. A script can read or write cookies without the document.cookie string. The preview's safety argument depends on no cookie access beyond the current page.

Cookie Store stays outside Slice 1. A future proposal must separately name which cookie operations are allowed and how the no-cookie boundary remains in force. Do not treat the document.cookie ban as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1033-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `cookieStore`.
- Add an inert fixture that checks for `cookieStore` without calling get or set.
- Keep a positive control that the existing document.cookie ban remains in force.
- State that lexical checks do not cover document.cookie.

M1033-01 does not authorize checker or test edits, cookie store, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `cookieStore` absence. document.cookie is already banned.
- **INFERRED:** no cookie-store-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, cookie store, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1033-01 remains owner-gated.

**Unit 1033 result:** a distinct `cookieStore` boundary is documented. Do not implement M1033-01 without owner approval.
