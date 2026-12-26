# Unit 409 — getHTML boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `getHTML`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize HTML serialization of the live DOM.

`Element.getHTML(options)` serializes the element's DOM to an HTML string, optionally including serializable shadow roots. Without options it behaves like reading `innerHTML`. It is distinct from U405 `setHTMLUnsafe` (the setter). The checker's `innerHTML` ban does not match the spelling `getHTML`. Shadow-root options were not a separate scan.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`getHTML` was re-scanned across those bytes on 2026-12-25. Absent. The checker contains an `innerHTML` pattern.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getHTML` pattern. It does forbid `innerHTML`.
2. The test module has no getHTML fixture. Not a test run.
3. The preview does not serialize elements to HTML strings. Filenames use `textContent`.
4. `SECURITY.md` does not define a getHTML policy.

**VERIFIED:** no getHTML guard, fixture, preview use, or SECURITY policy was found. The classic `innerHTML` ban exists and does not spell this method.

**INFERRED:** a future `element.getHTML()` call in inline script is not covered by the `innerHTML` ban. No claim covers shadow-root options or indirect paths.

## Boundary and threat considerations

The relevant surface is reading an HTML serialization. The preview's boundary text and controls are static nodes. A scripted serialization could capture live content (including any future dynamic insertions) and is not named by the existing sink bans. It is not a write sink, but it is a way to extract markup that the current intake design does not require.

`getHTML` stays outside Slice 1. A future proposal must separately name the source element and why HTML serialization would be required. Do not treat the `innerHTML` ban or U405 as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M409-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getHTML` that does not rely on the `innerHTML` spelling.
- Add an inert fixture that calls `getHTML` and does not assign `innerHTML`.
- Keep the existing `innerHTML` ban. Keep a positive control that `textContent` filename rendering remains allowed.
- State that lexical checks do not cover shadow-root options or indirect paths.

M409-01 does not authorize checker or test edits, HTML serialization, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getHTML` absence; `innerHTML` ban exists and does not contain this name.
- **INFERRED:** no getHTML-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, serializer, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M409-01 remains owner-gated.

**Unit 409 result:** a distinct `getHTML` boundary is documented. Do not implement M409-01 without owner approval.
