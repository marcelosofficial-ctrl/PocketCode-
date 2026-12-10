# Unit 204 — dynamic DOM resource-loading audit

**Date:** 2026-12-10  
**Scope:** Static mobile-preview checker coverage for dynamically created DOM elements that can load external resources. This is distinct from U191's static HTML/media/SVG/CSS resource-reference inventory and U200's iframe `srcdoc` audit.

## Result

**VERIFIED:** The current checker rejects external `<script src>` markup, static `link`/`img`/`iframe` elements with `src` or `href`, and the direct inline-script form `document.createElement("script")`. It does not contain a corresponding rule for dynamically creating other resource-bearing elements or assigning URL-bearing properties/attributes to them.

The relevant checker code is pinned at `scripts/check_mobile_prototype.py`, blob `c001976cca4e243d762e4fc3274d3f0cc6556890`:
- `FORBIDDEN_SCRIPT` lines 17–26 includes only the narrow `createElement("script")` pattern; it does not include resource-bearing element names, `new Image()`/`new Audio()`, or resource URL property/attribute sinks.
- `check_html()` lines 145–160 scans inline script blocks, rejects external script markup, and checks static `link`/`img`/`iframe` markup. The static element predicate does not inspect nodes created later by script.
- Existing guards for `innerHTML`, `outerHTML`, `insertAdjacentHTML` and `document.write` do not cover the distinct DOM-construction/property-assignment path.

## Exact source pins and inventory

| File | Blob SHA | Finding |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | Static markup plus direct script-element creation are checked; other dynamic resource elements/sinks are not. |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 252 statically counted `test_*` methods. Existing external-resource tests cover external script markup and linked static assets; no dynamic resource-node/property mutation fixture was found. |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | Current preview dynamically creates only `div` and `span` nodes for the file inventory (lines 98, 105, 108, 112); no dynamic resource element or URL-bearing resource assignment was found. |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | General outbound-network restriction remains a design requirement, not proof of browser enforcement. |

The current preview's `div`/`span` creation is an important positive control: a future rule must not ban `document.createElement()` indiscriminately.

## Gap and risk boundary

A script can construct a resource-capable node and assign a URL after the static HTML scan has already passed. Relevant direct forms to consider include:
- `document.createElement("img" | "iframe" | "link" | "audio" | "video" | "source" | "track" | "embed" | "object")`;
- `new Image()` and `new Audio()`;
- assignments such as `.src`, `.srcset`, `.href`, `.poster` and `.data`, or corresponding `setAttribute()` calls.

Depending on the element and attribute, assigning/activating these URL-bearing fields can cause the browser to fetch a resource. This audit establishes a **static checker coverage gap**, not that the current preview makes such a request: the pinned preview contains no such dynamic use. It also does not claim a regex can prove the absence of all dynamic resource loading. Computed-property and function-alias evasion are separately tracked in U197/U198; arbitrary reflection, indirect aliases and parser completeness remain outside this bounded audit.

## Proposed follow-up — M204-01 (owner-gated)

If the preview contract continues to prohibit all external resource loading, add inert checker mutation fixtures for:
1. Resource-bearing `createElement()` tag names and the `Image`/`Audio` constructors.
2. Direct URL-bearing property assignments and `setAttribute()` forms, including assignments before and after insertion where relevant.
3. Positive controls proving the preview's existing `div`/`span` inventory construction remains accepted.
4. Case/whitespace/quote variants supported by the checker's deliberately bounded static syntax policy.

Do not solve this by banning all `createElement()` or all `setAttribute()`; that would reject the current safe inventory-rendering path. Keep the fixture matrix narrow and explicit about what the regex checker can and cannot recognize. This proposal does not authorize checker/test edits or broaden Slice 1.

## Evidence and exclusions

- **VERIFIED:** Exact blob pins; checker predicates; 252 test methods; no dynamic resource-node or URL-sink fixture in the focused suite; current preview's four `createElement` calls create only `div`/`span`.
- **INFERRED:** Direct creation and URL assignment of the listed resource-bearing elements can initiate browser resource loading, depending on element semantics and insertion/activation.
- **NOT RUN:** Python checker/tests, CI, browser/network observation, device validation, runtime/host/provider checks.
- **UNCHANGED:** No checker, test, preview, SECURITY, runtime, provider, host, storage, transport, origin or deployment edits. No network request, spend, account creation or external action.
- **GATE:** G2 implementation remains unauthorized; M204-01 is owner-gated. Issue #1 remains OPEN with seven unchecked acceptance criteria; WP-09 remains BLOCKED.

**Next:** Unit 205 — refresh the queue and audit a distinct, unreviewed boundary. Do not implement M204-01 unless separately authorized.
