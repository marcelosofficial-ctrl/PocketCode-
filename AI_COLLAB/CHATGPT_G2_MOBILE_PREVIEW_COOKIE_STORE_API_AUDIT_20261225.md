# Unit 260 — Cookie Store API boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Cookie Store API. The checker has no `cookieStore` or `CookieStore` pattern, the tests have no cookie-store fixture, and `SECURITY.md` has no cookie-store policy. The checker scans inline script text only.

Cookie Store is an asynchronous cookie read/write/subscribe boundary (`cookieStore.get`, `set`, `delete`, and `change`). It is distinct from the checker's existing bans on `localStorage`, `sessionStorage`, and `indexedDB`. Those bans do not name cookies. It is unused in the preview, and this audit does not authorize it.

This audit did not scan `document.cookie`. Absence of `cookieStore` is not a finding about the legacy cookie setter.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` includes `localStorage`, `sessionStorage`, and `indexedDB`. It has no `cookieStore` or `CookieStore` pattern.
2. The test module has no inspected `cookieStore` identifier and no fixture for `get`, `set`, `delete`, or a `change` subscription. Not a test run.
3. The preview does not call `cookieStore`. Session state for the file list stays in a page-local array.
4. `SECURITY.md` discusses retention and credential separation at planning level. It does not define a Cookie Store policy.

**VERIFIED:** no Cookie Store-specific guard, fixture, preview use, or SECURITY policy was found. Storage bans for localStorage, sessionStorage, and IndexedDB are present and are different rules.

**INFERRED:** a future direct `cookieStore.set` call in inline script is not covered by a cookie-store-specific prohibition. No claim is made about `document.cookie`, cookie attributes, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.cookieStore.get`, `getAll`, `set`, `delete`, and the `change` event. A cookie can outlive the tab, be sent on later HTTP requests if a network path exists, and be marked `HttpOnly` or not. Cookie Store does not make a cookie secret. A browser API is not an application decision to persist draft text, file metadata, or a session identifier.

This preview's contract is no persistence of the draft beyond the page. Cookie Store stays outside Slice 1. A future proposal must separately name names, expiry, `SameSite`, and whether any value may be stored. Do not treat the localStorage ban as cookie coverage. A later pass should inventory `document.cookie` separately.

Upstream specification and browser support were **NOT RESEARCHED**.

## M260-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `cookieStore`.
- Add inert fixtures for `get`, `set`, `delete`, and a `change` listener.
- Keep a positive control that the in-memory `selected` array remains allowed.
- State that lexical checks do not cover `document.cookie` unless that pattern is added in its own unit, and do not cover indirect paths.

M260-01 does not authorize checker or test edits, cookies, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `cookieStore` absence in the four files; localStorage / sessionStorage / indexedDB bans exist.
- **INFERRED:** no Cookie Store-specific direct guard.
- **UNKNOWN:** `document.cookie` coverage. Browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, cookies, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M260-01 remains owner-gated.

**Unit 260 result:** a distinct Cookie Store boundary is documented. Do not implement M260-01 without owner approval.
