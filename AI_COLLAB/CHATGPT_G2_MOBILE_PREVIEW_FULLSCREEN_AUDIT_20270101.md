# Unit 1069 — requestFullscreen boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use Fullscreen. `requestFullscreen` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize fullscreen.

`element.requestFullscreen` lets script enter fullscreen mode. That can change the display mode after static checks have passed. It is distinct from ordinary CSS.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `requestFullscreen` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `requestFullscreen` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch fullscreen requests made later.
2. The test module has no requestFullscreen fixture. Not a test run.
3. The preview script does not call `requestFullscreen`.
4. `SECURITY.md` does not define a fullscreen policy.

**VERIFIED:** no `requestFullscreen` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `element.requestFullscreen()` call in inline script is not covered by a fullscreen prohibition. The existing bans can still fail if those names appear. No claim covers ordinary CSS.

## Boundary and threat considerations

The relevant surface is `requestFullscreen`. A script can take over the entire screen. The preview's safety argument depends on no display-mode changes beyond the current page.

Fullscreen stays outside Slice 1. A future proposal must separately name which elements may enter fullscreen and how the normal-display boundary remains in force. Do not treat ordinary CSS as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1069-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `requestFullscreen`.
- Add an inert fixture that checks for `requestFullscreen` without calling it.
- Keep a positive control that the existing CSS remains allowed.
- State that lexical checks do not cover ordinary CSS.

M1069-01 does not authorize checker or test edits, fullscreen, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `requestFullscreen` absence.
- **INFERRED:** no fullscreen-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, fullscreen, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1069-01 remains owner-gated.

**Unit 1069 result:** a distinct `requestFullscreen` boundary is documented. Do not implement M1069-01 without owner approval.
