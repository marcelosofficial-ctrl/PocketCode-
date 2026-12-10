# Unit 206 — constructable stylesheet adoption resource-loading audit

**Date:** 2026-12-10  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed branch HEAD:** `ce25575dc869a54df993eb5872e71cc1a91a8fd5`  
**Disposition:** exact-head source/test/preview inspection only. No checker/test edits, test execution, CI, browser, device or external actions.

## Result

**VERIFIED:** The mobile-preview checker does not guard constructable stylesheet creation, replacement, or adoption. This is a distinct path from U205's direct mutation of an existing stylesheet's rules/declarations: a script can build a separate stylesheet with resource-bearing CSS, then activate it by adopting it into a document or shadow root.

Exact checker pin: `scripts/check_mobile_prototype.py`, blob `c001976cca4e243d762e4fc3274d3f0cc6556890`.

- `FORBIDDEN_SCRIPT` (lines 17–28) has no `CSSStyleSheet`, `replaceSync`, `replace()`, or `adoptedStyleSheets` guard.
- `check_html()` (lines 149–159) scans inline script text against that finite pattern list and checks static resource markup; it does not interpret constructable stylesheet lifecycle or adoption.
- The checker does not execute JavaScript or resolve stylesheet state. Its text scan cannot prove what the browser will activate or request.

## Exact source and test pins

| File | Blob SHA | Finding |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | No constructable stylesheet creation/replacement/adoption guard. |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 252 statically counted `test_*` methods; no constructable stylesheet or adoption fixture. |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | Inline style block only; no constructable stylesheet API references. |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | Outbound network restriction remains a future execution-environment requirement, not a browser-page enforcement mechanism. |

A full-text scan of the pinned checker, focused tests and preview found no `CSSStyleSheet`, `adoptedStyleSheets` or `replaceSync` references. The 252 focused test methods contain no constructable-stylesheet fixture. The preview uses neither a constructed stylesheet nor a shadow root.

## Boundary and risk

Representative direct forms include:

- `const sheet = new CSSStyleSheet();`
- `sheet.replaceSync(".x { background-image: url(https://example.invalid/a.png) }");`
- `await sheet.replace(".x { background-image: url(https://example.invalid/a.png) }");`
- `document.adoptedStyleSheets = [...document.adoptedStyleSheets, sheet];`
- `shadowRoot.adoptedStyleSheets = [...shadowRoot.adoptedStyleSheets, sheet];`

Construction alone does not make the stylesheet active. Replacement supplies its rule text; adoption makes the constructed sheet participate in the document or shadow-root styling context. Resource-bearing declarations such as image or font URLs can then cause browser resource requests in applicable contexts. The examples are inert strings; this audit did not load or request them. Exact behavior depends on browser support, stylesheet adoption, CSS parsing, resource type and policy.

This establishes a **static checker coverage gap**, not current-preview egress. The pinned preview contains no constructable stylesheet or adoption API use. It is not evidence that browser network access is currently available or that any resource was requested.

U205 covered direct `insertRule()` and declaration mutation on stylesheet objects, and explicitly left constructable stylesheet replacement/adoption outside its scope. U206 closes that separate inventory boundary. This audit does not claim coverage of aliases, computed-property access, reflection, arbitrary CSS injection, or complete CSS parsing; those remain outside this bounded direct-syntax inspection.

## M206-01 — proposed bounded regression delta (owner-gated)

If the preview contract continues to prohibit external resource loading:

1. Add inert fixtures for `new CSSStyleSheet()` followed by `replaceSync()` or `replace()` with a resource-bearing declaration.
2. Add direct document and shadow-root `adoptedStyleSheets` assignment/append fixtures, including adoption of a previously populated constructed sheet.
3. Keep positive controls for constructed/adopted local-only rules if that behavior is intended to remain permissible.
4. Distinguish stylesheet construction, replacement and activation in test names and expected outcomes; do not imply construction alone fetches resources.
5. State the supported direct syntax and leave alias/computed/reflection completeness explicitly outside the proposed delta.

Do not ban all stylesheet creation or adoption without an owner decision about whether local constructed styles are permitted. Do not treat a URL-like string as a request without a resource-bearing CSS declaration and an activation context. No checker/test edit or implementation is authorized by this audit.

## Evidence and limits

- **VERIFIED:** Exact blob pins; checker pattern/scan boundaries; 252 statically counted test methods; no constructable stylesheet fixture or current-preview API use.
- **INFERRED:** A constructed stylesheet containing resource-bearing declarations can cause browser resource requests when adopted into an applicable styling context.
- **NOT RUN:** Python checker/tests, CI, browser/network observation, device validation, runtime, provider or host checks.
- **UNCHANGED:** No source, test, preview, SECURITY, runtime, provider, host, storage, transport, origin or deployment edits. No external request, spend, account creation or submission.
- **GATE:** G2 implementation remains unauthorized; M206-01 is owner-gated. Issue #1 remains OPEN with seven unchecked acceptance criteria; WP-09 remains BLOCKED.

**Unit 206 result:** distinct constructable-stylesheet replacement/adoption gap documented. Next: Unit 207 — refresh the live queue and inspect a separate unreviewed boundary without implementing owner-gated proposals.
