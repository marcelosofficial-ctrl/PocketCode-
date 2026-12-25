# Unit 346 — navigator.maxTouchPoints boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `9b0410289788b148cf4a9e35b20bc037ca0c5034`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use touch points. `navigator.maxTouchPoints` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize touch-point reads.

`navigator.maxTouchPoints` lets script read the maximum number of simultaneous touch points. That can expose device characteristics after static checks have passed. It is distinct from ordinary touch events and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `maxTouchPoints` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `maxTouchPoints` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch touch-point queries made later.
2. The test module has no maxTouchPoints fixture. Not a test run.
3. The preview script does not access `navigator.maxTouchPoints`.
4. `SECURITY.md` does not define a touch-point policy.

**VERIFIED:** no `navigator.maxTouchPoints` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.maxTouchPoints` read in inline script is not covered by a touch-point prohibition. Existing touch events do not cover this. No claim covers other input paths.

## Boundary and threat considerations

The relevant surface is `navigator.maxTouchPoints`. A script can read the touch capability. The preview's safety argument depends on no unexpected device-characteristic queries beyond the current page session.

Max touch points stays outside Slice 1. A future proposal must separately name which touch-point reads may be used and how the no-telemetry boundary remains in force. Do not treat touch events as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M346-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `maxTouchPoints`.
- Add an inert fixture that checks for `navigator.maxTouchPoints` without reading.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other input APIs or indirect paths.

M346-01 does not authorize checker or test edits, touch-point queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `maxTouchPoints` absence.
- **INFERRED:** no maxTouchPoints-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, maxTouchPoints, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M346-01 remains owner-gated.

**Unit 346 result:** a distinct `navigator.maxTouchPoints` boundary is documented. Do not implement M346-01 without owner approval.
