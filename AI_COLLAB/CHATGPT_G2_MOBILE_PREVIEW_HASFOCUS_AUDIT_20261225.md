# Unit 315 — document.hasFocus boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `2eb4c4f4c91d9e477e046ee532cd30a8f08564b7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.hasFocus`. It is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize focus polling.

`document.hasFocus` lets script query whether the document has focus. That can be used for activity detection after static checks have passed. It is distinct from ordinary event listeners and from the existing focus arbitration code.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `hasFocus` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `hasFocus` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch focus queries made later.
2. The test module has no hasFocus fixture. Not a test run.
3. The preview script does not call `document.hasFocus`. It uses focusin and pointerdown listeners for arbitration.
4. `SECURITY.md` does not define a focus-polling policy.

**VERIFIED:** no `document.hasFocus` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.hasFocus()` call in inline script is not covered by a focus-query prohibition. Existing event bans do not cover this method. No claim covers other focus paths.

## Boundary and threat considerations

The relevant surface is `document.hasFocus`. A script can poll focus state. The preview's safety argument depends on no unexpected activity detection beyond the current page session.

Focus queries stay outside Slice 1. A future proposal must separately name how focus may be observed and how the no-telemetry boundary remains in force. Do not treat the existing focus arbitration as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M315-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `hasFocus`.
- Add an inert fixture that checks for `document.hasFocus` without polling.
- Keep a positive control that the existing focus arbitration code remains allowed.
- State that lexical checks do not cover other focus APIs or indirect paths.

M315-01 does not authorize checker or test edits, focus polling, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `hasFocus` absence.
- **INFERRED:** no hasFocus-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, focus, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M315-01 remains owner-gated.

**Unit 315 result:** a distinct `document.hasFocus` boundary is documented. Do not implement M315-01 without owner approval.
