# Unit 1028 — navigator.windowControlsOverlay boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Window Controls Overlay API. `navigator.windowControlsOverlay` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize window-controls access.

`navigator.windowControlsOverlay` lets script query or draw over the title-bar area in installed PWAs. That can change the window chrome after static checks have passed. It is distinct from ordinary CSS.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `windowControlsOverlay` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `windowControlsOverlay` pattern. The checker requires specific static layout. Those checks read the file text. They do not watch overlay queries made later.
2. The test module has no windowControlsOverlay fixture. Not a test run.
3. The preview script does not access `navigator.windowControlsOverlay`.
4. `SECURITY.md` does not define a window-controls policy.

**VERIFIED:** no `windowControlsOverlay` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.windowControlsOverlay.visible` read in inline script is not covered by an overlay prohibition. The existing layout checks can still fail if required strings are removed. No claim covers ordinary CSS.

## Boundary and threat considerations

The relevant surface is `navigator.windowControlsOverlay`. A script can detect or draw into the title-bar area. The preview's safety argument depends on the page remaining in its normal presentation.

Window Controls Overlay stays outside Slice 1. A future proposal must separately name which overlay uses are allowed and how the normal-presentation boundary remains in force. Do not treat the CSS rules as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1028-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `windowControlsOverlay`.
- Add an inert fixture that reads `windowControlsOverlay.visible` without acting on it.
- Keep a positive control that the existing layout rules remain in force.
- State that lexical checks do not cover ordinary CSS.

M1028-01 does not authorize checker or test edits, window controls, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `windowControlsOverlay` absence.
- **INFERRED:** no window-controls-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, overlay, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1028-01 remains owner-gated.

**Unit 1028 result:** a distinct `navigator.windowControlsOverlay` boundary is documented. Do not implement M1028-01 without owner approval.
