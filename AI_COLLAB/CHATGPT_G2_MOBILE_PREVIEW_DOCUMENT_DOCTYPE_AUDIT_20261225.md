# Unit 380 — document.doctype boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `b7017562806e65c50aeba11c77be141bad640789`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the document type. `document.doctype` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize doctype access.

`document.doctype` lets script access the DocumentType node. That can expose document structure after static checks have passed. It is distinct from ordinary element queries and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `doctype` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `doctype` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch doctype access made later.
2. The test module has no doctype fixture. Not a test run.
3. The preview script does not access `document.doctype`.
4. `SECURITY.md` does not define a doctype policy.

**VERIFIED:** no `document.doctype` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.doctype` access in inline script is not covered by a doctype prohibition. Existing element queries do not cover this. No claim covers other structure paths.

## Boundary and threat considerations

The relevant surface is `document.doctype`. A script can access the DocumentType. The preview's safety argument depends on no unexpected structure queries beyond the current page session.

Doctype stays outside Slice 1. A future proposal must separately name which doctype operations may be used and how the no-telemetry boundary remains in force. Do not treat ordinary queries as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M380-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `doctype`.
- Add an inert fixture that checks for `document.doctype` without accessing.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other structure APIs or indirect paths.

M380-01 does not authorize checker or test edits, doctype access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `doctype` absence.
- **INFERRED:** no doctype-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, doctype, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M380-01 remains owner-gated.

**Unit 380 result:** a distinct `document.doctype` boundary is documented. Do not implement M380-01 without owner approval.
