# Unit 205 — CSSOM stylesheet-mutation resource-loading audit

**Date:** 2026-12-10  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed branch HEAD:** `3cdefe56e1f281c31c0b3e0165c23f0715f3566c`  
**Disposition:** exact-head source/test/preview inspection only. No checker/test edits, test execution, CI, browser, device or external actions.

## Result

**VERIFIED:** The mobile-preview checker has no guard for CSS Object Model (CSSOM) mutations that add resource-bearing CSS rules or declarations after the static stylesheet has been parsed. This is distinct from U191's static CSS-resource syntax inventory and U204's dynamically created resource-capable DOM elements and URL-bearing DOM attributes.

In `scripts/check_mobile_prototype.py` (blob `c001976cca4e243d762e4fc3274d3f0cc6556890`):

- `FORBIDDEN_SCRIPT` (lines 17–26) covers selected network, persistence, worker, dynamic-code and DOM APIs, but has no CSSOM rule/declaration mutation patterns such as `insertRule`, `CSSStyleDeclaration.setProperty`, or CSS declaration property writes.
- `check_html()` (lines 149–159) extracts inline script blocks and rejects selected script APIs, external script markup and static `link`/`img`/`iframe` resource markup. It does not inspect runtime stylesheet rule mutations or CSS declaration values.
- The static checker does not execute inline JavaScript or apply stylesheet mutations. A text-only check cannot establish browser request behavior.

## Exact source and test pins

| File | Blob SHA | Finding |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | No CSSOM resource-rule/declaration mutation guard in the forbidden patterns or `check_html()` path. |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 252 statically counted `test_*` methods; no CSSOM mutation fixture. |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | One inline stylesheet and the inventory script; no CSSOM rule/declaration mutation API usage. |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | Outbound network restriction is a future execution-environment requirement, not evidence of browser-page enforcement. |

The focused test suite includes a static external-stylesheet mutation fixture (test near line 173) and a CSS visibility/accessibility style mutation fixture (near line 705). Those do not exercise CSSOM insertion or resource-bearing declaration changes. The preview's CSS is inline and contains no `@import`, `url()` or `image-set()` resource reference; its script contains no `insertRule`, `setProperty`, `CSSStyleSheet`, `style.sheet` or equivalent CSSOM mutation.

## Boundary and risk

A script can mutate an already-attached stylesheet without adding a new `<link>`, `<img>` or other resource-bearing DOM node. Direct forms worth distinguishing include:

- `document.styleSheets[0].insertRule("@import url(https://example.invalid/a.css);", 0)`;
- `sheet.insertRule(".x { background-image: url(https://example.invalid/a.png) }", 0)`;
- `rule.style.setProperty("background-image", "url(https://example.invalid/a.png)")`;
- `rule.style.backgroundImage = "url(https://example.invalid/a.png)"` or a `cssText` assignment containing a resource URL.

In applicable stylesheet contexts, an accepted import or resource-bearing declaration can cause the browser to request the referenced resource. These are illustrative inert strings only; this audit did not load or request them. Exact browser behavior depends on stylesheet type, rule position, parsing and policy. This establishes a **static checker coverage gap**, not current-preview egress: the pinned preview contains no such CSSOM use.

This scope is intentionally about direct CSSOM rule/declaration mutation. It does not re-audit static CSS syntax (U191), DOM node/property resource sinks (U204), computed-property syntax (U197), or function aliases (U198). It does not claim a regex checker can prove absence of every CSS injection or indirect mutation. Constructable stylesheet replacement/adoption, arbitrary reflection, aliases and parser completeness are not asserted as covered here.

## M205-01 — proposed bounded regression delta (owner-gated)

If the preview contract continues to prohibit external resource loading:

1. Add inert mutation fixtures for direct `insertRule()` calls that introduce `@import url(...)` and resource-bearing declarations such as `background-image: url(...)`.
2. Add direct `CSSStyleDeclaration.setProperty()`, property assignment and `cssText` mutation fixtures where the resource-bearing value is explicit.
3. Keep positive controls for non-resource CSSOM changes (for example a local `color` declaration) if those changes are intended to remain permissible.
4. State the supported direct-call syntax and explicitly exclude alias/computed/reflection completeness, which have separate audit items.

Do not ban all stylesheet or CSSOM mutation merely to catch resource loads; that would conflate benign local style changes with external requests. Do not treat a `url()`-looking string in arbitrary JavaScript text as a request without its CSS sink context. No checker/test edit or implementation is authorized by this audit.

## Evidence and limits

- **VERIFIED:** Exact blob pins; checker pattern and scan boundaries; 252 statically counted test methods; no CSSOM-specific mutation fixture; current preview contains no CSSOM mutation API use or external CSS resource syntax.
- **INFERRED:** Direct CSSOM insertion/declaration writes can initiate browser resource loading in applicable stylesheet contexts.
- **NOT RUN:** Python checker/tests, CI, browser/network observation, device validation, runtime, provider or host checks.
- **UNCHANGED:** No source, test, preview, SECURITY, runtime, provider, host, storage, transport, origin or deployment edits. No external request, spend, account creation or submission.
- **GATE:** G2 implementation remains unauthorized; M205-01 is owner-gated. Issue #1 remains OPEN with seven unchecked acceptance criteria; WP-09 remains BLOCKED.

**Unit 205 result:** distinct CSSOM resource-mutation checker gap documented. Next: Unit 206 — refresh the live queue and inspect a separate unreviewed boundary without implementing owner-gated proposals.
