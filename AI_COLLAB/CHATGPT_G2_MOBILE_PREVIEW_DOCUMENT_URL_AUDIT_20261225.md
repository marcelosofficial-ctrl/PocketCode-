# Unit 356 — document.URL boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `66250dcd63a242984bd80827fe81981a8625fdb8`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the document URL. `document.URL` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize URL reads. Note: location.hash was audited as U348.

`document.URL` lets script read the full document URL string. That can expose location details after static checks have passed. It is distinct from location.hash and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `document.URL` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `document.URL` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch URL queries made later.
2. The test module has no document.URL fixture. Not a test run.
3. The preview script does not access `document.URL`.
4. `SECURITY.md` does not define a document-URL policy.

**VERIFIED:** no `document.URL` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.URL` read in inline script is not covered by a document-URL prohibition. The U348 location.hash audit does not cover this. No claim covers other location paths.

## Boundary and threat considerations

The relevant surface is `document.URL`. A script can read the full URL. The preview's safety argument depends on no unexpected location queries beyond the current page session.

Document URL stays outside Slice 1. A future proposal must separately name which URL reads may be used and how the no-telemetry boundary remains in force. Do not treat location.hash as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M356-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `document.URL`.
- Add an inert fixture that checks for `document.URL` without reading.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other location APIs or indirect paths.

M356-01 does not authorize checker or test edits, URL queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `document.URL` absence.
- **INFERRED:** no document.URL-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, document.URL, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M356-01 remains owner-gated.

**Unit 356 result:** a distinct `document.URL` boundary is documented. Do not implement M356-01 without owner approval.
