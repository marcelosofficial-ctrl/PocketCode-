# Unit 360 — window.parent boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `427b6abbcaa9971c0418cab0bc29544dd290d702`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the parent window. `window.parent` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize parent access. Note: window.opener was audited as U353; window.frameElement was audited as U357.

`window.parent` lets script access the parent browsing context. That can enable cross-frame communication after static checks have passed. It is distinct from opener and frameElement and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `parent` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `window.parent` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch parent access made later.
2. The test module has no window.parent fixture. Not a test run.
3. The preview script does not access `window.parent`.
4. `SECURITY.md` does not define a parent policy.

**VERIFIED:** no `window.parent` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.parent` access in inline script is not covered by a parent prohibition. The U353 and U357 audits do not cover this. No claim covers other frame paths.

## Boundary and threat considerations

The relevant surface is `window.parent`. A script can access the parent context. The preview's safety argument depends on no unexpected cross-frame access beyond the current page session.

Parent stays outside Slice 1. A future proposal must separately name which parent operations may be used and how the no-telemetry boundary remains in force. Do not treat opener or frameElement as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M360-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `window.parent`.
- Add an inert fixture that checks for `window.parent` without accessing.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other frame APIs or indirect paths.

M360-01 does not authorize checker or test edits, parent access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `window.parent` absence.
- **INFERRED:** no window.parent-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, window.parent, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M360-01 remains owner-gated.

**Unit 360 result:** a distinct `window.parent` boundary is documented. Do not implement M360-01 without owner approval.
