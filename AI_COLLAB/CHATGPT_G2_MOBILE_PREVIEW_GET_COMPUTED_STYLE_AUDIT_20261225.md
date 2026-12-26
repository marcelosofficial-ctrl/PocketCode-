# Unit 402 — getComputedStyle boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `getComputedStyle`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize reading used CSS values.

`getComputedStyle` returns the style the browser is actually using, including values that came from a stylesheet, a cascade, or a pseudo-element. That is a read. It is distinct from U284 `adoptedStyleSheets`, which installs a new sheet. The checker's static layout tests read the file text. They do not call this API.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`getComputedStyle` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. The checker has no `getComputedStyle` pattern. Its layout checks look for required CSS strings in the file.
2. The test module has no `getComputedStyle` fixture. Not a test run.
3. The preview does not read computed style. Visibility of the boundary text is a property of the static CSS.
4. `SECURITY.md` does not define a computed-style policy.

**VERIFIED:** no `getComputedStyle` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `getComputedStyle(element)` call in inline script is not covered by the static CSS checks. No claim covers reading `element.style`, which is a different spelling, or indirect paths.

## Boundary and threat considerations

The relevant surface is `getComputedStyle(element, pseudoElt)` and the returned `CSSStyleDeclaration`. Script can learn whether a boundary statement is `display: none`, what `content` a pseudo-element generated, and the used font size. That does not by itself change the page. It does let later script branch on the rendered result of a stylesheet the static checker already accepted. A computed-style read is not permission to hide the Run explanation or to treat a visual state as a security decision.

`getComputedStyle` stays outside Slice 1. A future proposal must separately name which elements and which pseudo-elements may be read. Do not treat U284 or the static CSS checks as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M402-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getComputedStyle`.
- Add an inert fixture that reads `display` and does not assign `adoptedStyleSheets`.
- Keep a positive control that the existing static style block remains allowed.
- State that lexical checks do not cover `element.style` unless that unit is added, and do not cover indirect paths.

M402-01 does not authorize checker or test edits, computed-style reads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getComputedStyle` absence.
- **INFERRED:** no computed-style-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, style, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M402-01 remains owner-gated.

**Unit 402 result:** a distinct `getComputedStyle` boundary is documented. Do not implement M402-01 without owner approval.
