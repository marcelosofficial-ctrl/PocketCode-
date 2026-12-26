# Unit 365 — document.title boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `03819062e49d463d335411d76a0069c3611f8b9e`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the document title. `document.title` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize title reads or writes.

`document.title` lets script read or set the document title. That can affect the browsing context after static checks have passed. It is distinct from ordinary title elements and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `document.title` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `document.title` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch title operations made later.
2. The test module has no document.title fixture. Not a test run.
3. The preview script does not access `document.title`.
4. `SECURITY.md` does not define a title policy.

**VERIFIED:** no `document.title` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.title` read or assignment in inline script is not covered by a title prohibition. Existing title elements do not cover this. No claim covers other metadata paths.

## Boundary and threat considerations

The relevant surface is `document.title`. A script can read or set the title. The preview's safety argument depends on no unexpected title manipulation beyond the current page session.

Document title stays outside Slice 1. A future proposal must separately name which title operations may be used and how the no-telemetry boundary remains in force. Do not treat static title elements as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M365-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `document.title`.
- Add an inert fixture that checks for `document.title` without reading or writing.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other metadata APIs or indirect paths.

M365-01 does not authorize checker or test edits, title operations, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `document.title` absence.
- **INFERRED:** no document.title-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, document.title, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M365-01 remains owner-gated.

**Unit 365 result:** a distinct `document.title` boundary is documented. Do not implement M365-01 without owner approval.
