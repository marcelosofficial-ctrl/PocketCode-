# Unit 405 — setHTMLUnsafe boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `setHTMLUnsafe`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize unsanitized HTML parsing.

`Element.setHTMLUnsafe` parses a string as HTML and replaces the element's children. The name says the parse is not sanitized. It can also create declarative shadow roots. The checker's `innerHTML` ban does not match the spelling `setHTMLUnsafe`. U264 covered the Sanitizer API, which is the opposite tool. `getHTML` and `parseHTMLUnsafe` were not this unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`setHTMLUnsafe` was re-scanned across those bytes on 2026-12-25. The checker does contain an `innerHTML` pattern. It does not contain `setHTMLUnsafe`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `setHTMLUnsafe` pattern. It does forbid `innerHTML`, `outerHTML`, `insertAdjacentHTML`, and `document.write`.
2. The test module has no `setHTMLUnsafe` fixture. Not a test run.
3. The preview does not parse HTML from a string. Filenames use `textContent`.
4. `SECURITY.md` does not define a `setHTMLUnsafe` policy.

**VERIFIED:** no `setHTMLUnsafe` guard, fixture, preview use, or SECURITY policy was found. The classic HTML-sink bans exist and do not spell this method.

**INFERRED:** a future `element.setHTMLUnsafe(html)` call in inline script is not covered by the `innerHTML` ban. No claim covers `getHTML` or `parseHTMLUnsafe`, or indirect paths.

## Boundary and threat considerations

The relevant surface is `setHTMLUnsafe(html)`. The browser builds real nodes from the string, including elements and, where supported, a declarative shadow root. That is an HTML injection sink with a different name from `innerHTML`. The preview's boundary text and controls are supposed to stay the nodes in the file. A newer parser is not permission to replace them from a string, and it is not covered by a ban that only names the old sink.

`setHTMLUnsafe` stays outside Slice 1. A future proposal must separately name the string source and why unsanitized HTML would be required. Do not treat the `innerHTML` ban or U264 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M405-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `setHTMLUnsafe` that does not rely on the `innerHTML` spelling.
- Add an inert fixture that calls `setHTMLUnsafe` and does not assign `innerHTML`.
- Keep the existing `innerHTML` ban. Keep a positive control that `textContent` filename rendering remains allowed.
- State that lexical checks do not cover `parseHTMLUnsafe` unless that unit is added, and do not cover indirect paths.

M405-01 does not authorize checker or test edits, unsanitized HTML, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `setHTMLUnsafe` absence; `innerHTML` ban exists and does not contain this name.
- **INFERRED:** no setHTMLUnsafe-specific direct guard.
- **UNKNOWN:** browser support and any future product need. `getHTML` was not scanned as this unit.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, parser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M405-01 remains owner-gated.

**Unit 405 result:** a distinct `setHTMLUnsafe` boundary is documented. Do not implement M405-01 without owner approval.
