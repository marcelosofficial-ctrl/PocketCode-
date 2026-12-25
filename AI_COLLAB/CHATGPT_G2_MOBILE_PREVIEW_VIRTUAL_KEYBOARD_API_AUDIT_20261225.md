# Unit 257 — Virtual Keyboard API boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Virtual Keyboard API. The checker has no `navigator.virtualKeyboard` pattern, the tests have no virtual-keyboard fixture, and `SECURITY.md` has no on-screen-keyboard geometry or overlay policy. The checker scans inline script text only.

The Virtual Keyboard API can show or hide the on-screen keyboard and report its bounding rectangle, including overlay geometry. That is distinct from U254 Keyboard Lock, which covers capturing system keys, and from the preview's ordinary focus behavior. It is unused, and this audit does not authorize it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `virtualKeyboard`, `VirtualKeyboard`, or `geometrychange` pattern. The checker does require visible focus and rejects `autofocus` and `tabindex` overrides. Those rules are not a virtual-keyboard control prohibition.
2. The test module has no inspected virtual-keyboard identifier and no fixture for `show()`, `hide()`, `overlaysContent`, or `boundingRect`. Not a test run.
3. The preview focuses the file picker after Clear and lets the browser show a keyboard for the textarea. It does not read keyboard geometry or force the keyboard open or closed.
4. `SECURITY.md` does not define an on-screen-keyboard control or geometry policy.

**VERIFIED:** no virtual-keyboard-specific guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future direct `navigator.virtualKeyboard.show()` or geometry read in inline script is not covered by a virtual-keyboard-specific prohibition. Other predicates may still reject some mutations. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.virtualKeyboard.show()`, `hide()`, the `overlaysContent` flag, and the `geometrychange` event with `boundingRect`. Forcing the keyboard can cover controls or fight the browser's own focus policy. Geometry can reveal whether an on-screen keyboard is open and how much of the viewport it covers. A browser API is not an application decision to override the user's keyboard or to treat geometry as task evidence.

This phone-first preview should keep the platform keyboard behavior. Virtual Keyboard control stays outside Slice 1. A future proposal must separately name show/hide conditions, overlay policy, and whether geometry may be stored. Do not treat `element.focus()` or Keyboard Lock as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M257-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `navigator.virtualKeyboard`.
- Add inert fixtures for `show`, `hide`, `overlaysContent`, and `geometrychange`.
- Keep a positive control that the existing `picker.focus()` after Clear remains allowed.
- State that lexical checks do not cover indirect paths.

M257-01 does not authorize checker or test edits, keyboard control, geometry collection, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; identifier absence in the four files.
- **INFERRED:** no virtual-keyboard-specific direct guard in the checker tuple.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, virtual keyboard, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M257-01 remains owner-gated.

**Unit 257 result:** a distinct Virtual Keyboard control boundary is documented. Do not implement M257-01 without owner approval.
