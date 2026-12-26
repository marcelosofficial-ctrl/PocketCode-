# Unit 557 — navigator.virtualKeyboard boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not access `navigator.virtualKeyboard`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize the Virtual Keyboard API.

`navigator.virtualKeyboard` returns a VirtualKeyboard object for controlling the on-screen keyboard. It is part of the Virtual Keyboard API. Distinct from ordinary input focus. The checker's bans do not name this property. The preview does not access navigator.virtualKeyboard.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.virtualKeyboard` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `virtualKeyboard` pattern.
2. The test module has no virtualKeyboard fixture. Not a test run.
3. The preview does not access navigator.virtualKeyboard. Input is ordinary textarea.
4. `SECURITY.md` does not define a virtualKeyboard policy.

**VERIFIED:** no virtualKeyboard guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.virtualKeyboard` access in inline script is not covered by existing bans. No claim covers ordinary input focus.

## Boundary and threat considerations

The relevant surface is controlling the virtual keyboard. The preview is a static intake page with no need for keyboard geometry or overlays. A scripted access is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. virtualKeyboard can resize or overlay content the intake design does not require.

navigator.virtualKeyboard stays outside Slice 1. A future proposal must separately name why virtual-keyboard control would be required. Do not treat ordinary input focus as this property.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M557-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `virtualKeyboard`.
- Add an inert fixture that accesses `navigator.virtualKeyboard` and does not use ordinary input focus.
- Keep a positive control that ordinary textarea remains allowed.
- State that lexical checks do not cover ordinary input focus unless that unit is added.

M557-01 does not authorize checker or test edits, virtualKeyboard, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `virtualKeyboard` absence.
- **INFERRED:** no virtualKeyboard-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M557-01 remains owner-gated.

**Unit 557 result:** a distinct `navigator.virtualKeyboard` boundary is documented. Do not implement M557-01 without owner approval.
