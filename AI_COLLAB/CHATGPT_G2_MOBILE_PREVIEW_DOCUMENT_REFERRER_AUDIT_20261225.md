# Unit 362 — document.referrer boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `3cac3e48fb68508b9ec0f6cafd08c1881436575b`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the document referrer. `document.referrer` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize referrer reads. Note: document.URL was audited as U356; document.domain was audited as U359.

`document.referrer` lets script read the URL of the referring page. That can expose navigation history after static checks have passed. It is distinct from document.URL and domain and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `referrer` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `referrer` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch referrer queries made later.
2. The test module has no referrer fixture. Not a test run.
3. The preview script does not access `document.referrer`.
4. `SECURITY.md` does not define a referrer policy.

**VERIFIED:** no `document.referrer` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.referrer` read in inline script is not covered by a referrer prohibition. The U356 and U359 audits do not cover this. No claim covers other navigation paths.

## Boundary and threat considerations

The relevant surface is `document.referrer`. A script can read the referring URL. The preview's safety argument depends on no unexpected navigation-history queries beyond the current page session.

Referrer stays outside Slice 1. A future proposal must separately name which referrer reads may be used and how the no-telemetry boundary remains in force. Do not treat document.URL or domain as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M362-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `referrer`.
- Add an inert fixture that checks for `document.referrer` without reading.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other navigation APIs or indirect paths.

M362-01 does not authorize checker or test edits, referrer queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `referrer` absence.
- **INFERRED:** no referrer-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, referrer, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M362-01 remains owner-gated.

**Unit 362 result:** a distinct `document.referrer` boundary is documented. Do not implement M362-01 without owner approval.
