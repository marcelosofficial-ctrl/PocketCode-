# Unit 261 — document.cookie boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only. This is the follow-up U260 left open.

## Executive finding

The pinned preview does not use `document.cookie`. The word `cookie` does not occur in the checker, the tests, the preview, or `SECURITY.md`. The checker bans `localStorage`, `sessionStorage`, and `indexedDB`. It has no cookie pattern. U260 covered the Cookie Store API only and explicitly did not scan `document.cookie`.

`document.cookie` is the legacy synchronous cookie getter and setter. It is a different surface from `cookieStore`. It is unused here, and this audit does not authorize it.

## Exact source pins

Fetched from commit `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`. Git blob SHAs recomputed from those bytes. Later documentation commits did not change these four blobs. Re-scanned on 2026-12-25 from the saved pin bytes.

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

## Verified repository observations

1. `FORBIDDEN_SCRIPT` includes `localStorage`, `sessionStorage`, and `indexedDB`. It has no `cookie` pattern and no `document.cookie` pattern.
2. The test module has 252 statically counted `test_*` methods and no occurrence of `cookie`. No fixture covers reading or assigning `document.cookie`. Not a test run.
3. The preview keeps the selected-file list in a page-local array. It does not read or write `document.cookie`.
4. `SECURITY.md` does not define a cookie name, expiry, `SameSite`, or `document.cookie` policy. The word `cookie` is absent there too.

**VERIFIED:** no `document.cookie` use, no cookie fixture, and no cookie policy string were found. Storage bans for localStorage, sessionStorage, and IndexedDB are present and are different rules. U260's Cookie Store finding is not this finding.

**INFERRED:** a future direct `document.cookie` read or assignment in inline script is not covered by a cookie-specific prohibition. No claim covers cookies set by response headers, a future host, or indirect paths.

## Boundary and threat considerations

The relevant surface is reading `document.cookie` and assigning a `name=value; attribute` string. A script-visible cookie can outlive the tab and, if a later request is allowed, be attached by the browser. Attributes such as `Secure`, `SameSite`, and `Max-Age` are not enforced by this preview because the assignment does not exist. A storage ban on localStorage does not block this setter.

This preview's contract is no draft persistence beyond the page. `document.cookie` stays outside Slice 1. A future proposal must separately name the cookie name, lifetime, `SameSite`, and whether any draft text or file metadata may be stored. Do not treat U260 or the localStorage ban as this coverage.

Upstream specification and browser support were **NOT RESEARCHED**.

## M261-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `document.cookie`.
- Add inert fixtures for a read and for an assignment with `Max-Age`.
- Keep a positive control that the in-memory `selected` array remains allowed.
- Keep the Cookie Store proposal (M260-01) separate. State that lexical checks do not cover `Set-Cookie` headers or indirect paths.

M261-01 does not authorize checker or test edits, cookies, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; the substring `cookie` is absent from all four pinned files; localStorage / sessionStorage / indexedDB bans exist.
- **INFERRED:** no `document.cookie` direct guard in the checker tuple.
- **UNKNOWN:** response-header cookies and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, cookies, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M261-01 remains owner-gated.

**Unit 261 result:** the legacy `document.cookie` boundary is documented separately from Cookie Store. Do not implement M261-01 without owner approval.
