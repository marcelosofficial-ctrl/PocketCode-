# Unit 1023 — navigator.virtualKeyboard boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Virtual Keyboard API. `navigator.virtualKeyboard` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize virtual-keyboard control.

`navigator.virtualKeyboard.show` and `.hide` let script control the on-screen keyboard. That can change input behavior after static checks have passed. It is distinct from ordinary focus and from the Keyboard API lock.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `virtualKeyboard` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `virtualKeyboard` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch virtual-keyboard calls made later.
2. The test module has no virtualKeyboard fixture. Not a test run.
3. The preview script does not access `navigator.virtualKeyboard`.
4. `SECURITY.md` does not define a virtual-keyboard policy.

**VERIFIED:** no `virtualKeyboard` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.virtualKeyboard.show()` call in inline script is not covered by a virtual-keyboard prohibition. The existing bans can still fail if those names appear. No claim covers ordinary focus or keyboard lock.

## Boundary and threat considerations

The relevant surface is `navigator.virtualKeyboard.show()`. A script can force the on-screen keyboard to appear. The preview's safety argument depends on normal keyboard behavior remaining intact.

Virtual Keyboard stays outside Slice 1. A future proposal must separately name which keyboard actions are allowed and how the normal-input boundary remains in force. Do not treat ordinary focus as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1023-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `virtualKeyboard`.
- Add an inert fixture that checks for `navigator.virtualKeyboard` without showing it.
- Keep a positive control that the existing focus handling remains allowed.
- State that lexical checks do not cover keyboard lock.

M1023-01 does not authorize checker or test edits, virtual keyboard, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `virtualKeyboard` absence.
- **INFERRED:** no virtual-keyboard-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, virtual keyboard, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1023-01 remains owner-gated.

**Unit 1023 result:** a distinct `navigator.virtualKeyboard` boundary is documented. Do not implement M1023-01 without owner approval.
