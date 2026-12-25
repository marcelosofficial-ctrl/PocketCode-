# Unit 263 — EditContext API boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the EditContext API. `EditContext` is absent from the checker, tests, preview, and `SECURITY.md`. The checker has no IME or composition-buffer pattern. The preview's source box is a native `<textarea>`. This audit does not authorize a custom editable surface.

EditContext lets a page own the text buffer used by an input method editor instead of using a textarea or contenteditable element. That is distinct from U257 Virtual Keyboard, which covers showing the on-screen keyboard, and from the preview's existing textarea limits.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `EditContext` was re-scanned on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `EditContext` pattern. It does forbid `innerHTML`, `outerHTML`, `insertAdjacentHTML`, and `document.write`. Those are markup-injection bans, not an EditContext ban.
2. The test module has no inspected `EditContext` identifier and no fixture for `updateText`, `updateSelection`, `textupdate`, or `characterBounds`. Not a test run.
3. The preview edits source through a labeled textarea with `maxlength="65536"`. It does not attach an `EditContext`.
4. `SECURITY.md` does not define a custom text-buffer or IME policy.

**VERIFIED:** no EditContext-specific guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future direct `new EditContext` in inline script is not covered by an EditContext-specific prohibition. Other predicates may still reject some mutations. No claim covers `contenteditable`, which was not the scanned identifier, or indirect paths.

## Boundary and threat considerations

The relevant surface is constructing `EditContext`, attaching it to an element, receiving `textupdate` and `textformatupdate`, and calling `updateText` / `updateSelection`. The page then holds the draft buffer and the composition range itself. That can bypass the native textarea's `maxlength` unless the page reimplements it, and it can place draft text into a custom renderer. A browser API is not an application decision to replace the textarea or to drop the 65,536-character limit.

This preview should keep the native textarea. EditContext stays outside Slice 1. A future proposal must separately name the character limit, composition handling, and where the buffer is rendered. Do not treat the textarea or Virtual Keyboard audit as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M263-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `EditContext`.
- Add an inert fixture for construction, `updateText`, and a `textupdate` listener.
- Keep a positive control that the existing textarea remains allowed.
- State that lexical checks do not cover indirect paths.

M263-01 does not authorize checker or test edits, a custom editor, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `EditContext` absence in the four files.
- **INFERRED:** no EditContext-specific direct guard. `contenteditable` was not scanned.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, IME, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M263-01 remains owner-gated.

**Unit 263 result:** a distinct EditContext boundary is documented. Do not implement M263-01 without owner approval.
