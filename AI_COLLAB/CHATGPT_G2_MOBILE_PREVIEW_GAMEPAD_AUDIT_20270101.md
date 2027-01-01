# Unit 1021 — navigator.getGamepads boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Gamepad API. `navigator.getGamepads` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize gamepad access.

`navigator.getGamepads` lets script read connected game controllers. That can collect input data after static checks have passed. It is distinct from ordinary pointer and keyboard events.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `getGamepads` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `gamepad` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch gamepad reads made later.
2. The test module has no gamepad fixture. Not a test run.
3. The preview script does not call `navigator.getGamepads`.
4. `SECURITY.md` does not define a gamepad policy.

**VERIFIED:** no `getGamepads` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.getGamepads()` call in inline script is not covered by a gamepad prohibition. The existing bans can still fail if those names appear. No claim covers ordinary pointer events.

## Boundary and threat considerations

The relevant surface is `navigator.getGamepads()`. A script can read button and axis state from controllers. The preview's safety argument depends on no external input devices beyond the current page.

Gamepad access stays outside Slice 1. A future proposal must separately name which gamepads may be read and how the normal-input boundary remains in force. Do not treat ordinary events as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1021-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getGamepads`.
- Add an inert fixture that calls `navigator.getGamepads` without using the result.
- Keep a positive control that the existing pointer events remain allowed.
- State that lexical checks do not cover ordinary pointer events.

M1021-01 does not authorize checker or test edits, gamepads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getGamepads` absence.
- **INFERRED:** no gamepad-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, gamepad, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1021-01 remains owner-gated.

**Unit 1021 result:** a distinct `navigator.getGamepads` boundary is documented. Do not implement M1021-01 without owner approval.
