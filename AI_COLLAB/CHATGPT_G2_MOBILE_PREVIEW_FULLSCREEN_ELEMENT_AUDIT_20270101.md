# Unit 1008 — document.fullscreenElement boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Fullscreen API. `document.fullscreenElement` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize fullscreen.

`element.requestFullscreen` and `document.fullscreenElement` let script enter and check fullscreen mode. That can change the presentation after static checks have passed. It is distinct from ordinary CSS and from picture-in-picture.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `fullscreenElement` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `fullscreen` pattern. The checker requires specific static layout. Those checks read the file text. They do not watch fullscreen requests made later.
2. The test module has no fullscreen fixture. Not a test run.
3. The preview script does not access `document.fullscreenElement` or call `requestFullscreen`.
4. `SECURITY.md` does not define a fullscreen policy.

**VERIFIED:** no `fullscreenElement` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `requestFullscreen` call in inline script is not covered by a fullscreen prohibition. The existing layout checks can still fail if required strings are removed. No claim covers picture-in-picture.

## Boundary and threat considerations

The relevant surface is `element.requestFullscreen()`. A script can take over the full screen. The preview's safety argument depends on the page remaining in its normal presentation.

Fullscreen stays outside Slice 1. A future proposal must separately name which elements may enter fullscreen and how the normal-presentation boundary remains in force. Do not treat the CSS rules as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1008-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `fullscreen` or `requestFullscreen`.
- Add an inert fixture that checks `document.fullscreenElement` without requesting it.
- Keep a positive control that the existing layout rules remain in force.
- State that lexical checks do not cover picture-in-picture.

M1008-01 does not authorize checker or test edits, fullscreen, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `fullscreenElement` absence.
- **INFERRED:** no fullscreen-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, fullscreen, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1008-01 remains owner-gated.

**Unit 1008 result:** a distinct `document.fullscreenElement` boundary is documented. Do not implement M1008-01 without owner approval.
