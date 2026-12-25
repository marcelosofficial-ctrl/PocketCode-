# Unit 347 — document.compatMode boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `9b0410289788b148cf4a9e35b20bc037ca0c5034`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use compatibility mode. `document.compatMode` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize compat-mode reads.

`document.compatMode` lets script query whether the document is in quirks or standards mode. That can influence rendering assumptions after static checks have passed. It is distinct from ordinary DOCTYPE and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `compatMode` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `compatMode` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch compat-mode queries made later.
2. The test module has no compatMode fixture. Not a test run.
3. The preview script does not access `document.compatMode`.
4. `SECURITY.md` does not define a compat-mode policy.

**VERIFIED:** no `document.compatMode` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.compatMode` read in inline script is not covered by a compat-mode prohibition. Existing DOCTYPE does not cover this. No claim covers other rendering paths.

## Boundary and threat considerations

The relevant surface is `document.compatMode`. A script can query quirks versus standards mode. The preview's safety argument depends on no unexpected rendering-mode queries beyond the current page session.

Compat mode stays outside Slice 1. A future proposal must separately name which compat-mode reads may be used and how the no-telemetry boundary remains in force. Do not treat DOCTYPE as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M347-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `compatMode`.
- Add an inert fixture that checks for `document.compatMode` without reading.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other rendering APIs or indirect paths.

M347-01 does not authorize checker or test edits, compat-mode queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `compatMode` absence.
- **INFERRED:** no compatMode-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, compatMode, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M347-01 remains owner-gated.

**Unit 347 result:** a distinct `document.compatMode` boundary is documented. Do not implement M347-01 without owner approval.
