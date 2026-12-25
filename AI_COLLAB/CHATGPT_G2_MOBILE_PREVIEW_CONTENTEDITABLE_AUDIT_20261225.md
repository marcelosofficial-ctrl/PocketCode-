# Unit 272 — contenteditable boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only. This closes the unscanned item left by U263.

## Executive finding

The pinned preview does not use `contenteditable`. That attribute is absent from the checker, tests, preview HTML, and `SECURITY.md`. The source editor is a native `<textarea>` with `maxlength="65536"`. This audit does not authorize a contenteditable surface.

`contenteditable` turns an element into a rich-text editor. Pasted or scripted HTML can become live DOM. That is distinct from U263 EditContext, which is a script API for a custom buffer, and from the checker's `innerHTML` ban, which does not match the attribute name `contenteditable`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and HTML structure checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview markup and inline script |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `contenteditable` was scanned across all four files on 2026-12-25, including the preview markup, not only the inline script.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `contenteditable` pattern. It does forbid `innerHTML`, `outerHTML`, `insertAdjacentHTML`, and `document.write`. Those patterns do not match the attribute `contenteditable`.
2. The test module has no `contenteditable` fixture for an element, `designMode`, or reading `innerHTML` from an editable root. Not a test run. `designMode` was not the scanned identifier.
3. The preview's only editor is the labeled textarea. Filenames use `textContent`. No element sets `contenteditable`.
4. `SECURITY.md` does not define a rich-text or contenteditable policy.

**VERIFIED:** no contenteditable guard, fixture, markup, or SECURITY policy was found. Classic HTML-sink bans exist and are different rules.

**INFERRED:** a future `contenteditable` attribute in the preview markup is not covered by a dedicated prohibition. A mutation that also assigns `innerHTML` may still trip that separate ban. No claim covers `designMode` or indirect paths.

## Boundary and threat considerations

The relevant surface is the `contenteditable` attribute and the DOM that the browser builds from typing or paste. A paste can insert elements, links, or event-handler attributes unless the page intercepts the paste. The native textarea does not parse pasted HTML into elements. Replacing it with a contenteditable region would drop the `maxlength` enforcement unless the page rebuilds it, and it would create an HTML parser in a plain-text preview.

The textarea stays the editor. `contenteditable` stays outside Slice 1. A future proposal must separately name paste handling, the character limit, and why HTML editing would be required. Do not treat the `innerHTML` ban or the EditContext audit as this attribute.

Upstream specification and browser support were **NOT RESEARCHED**.

## M272-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a check that rejects a `contenteditable` attribute anywhere in the preview HTML, not only inside a script string.
- Add an inert fixture with `<div contenteditable>` and one that sets the property from script.
- Keep a positive control that the existing textarea remains allowed.
- State that lexical checks do not cover `designMode` unless that name is added in its own unit, and do not cover indirect paths.

M272-01 does not authorize checker or test edits, a rich-text editor, HTML paste, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `contenteditable` absence in markup and in the other three files; HTML-sink bans exist.
- **INFERRED:** no contenteditable-specific direct guard. `designMode` was not scanned.
- **UNKNOWN:** browser paste behavior and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, editor, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M272-01 remains owner-gated.

**Unit 272 result:** a distinct `contenteditable` boundary is documented. Do not implement M272-01 without owner approval.
