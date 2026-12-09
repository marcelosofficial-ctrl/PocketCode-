# G2 — mobile preview external-resource loading audit

**Unit:** 191  
**Date:** 2026-12-09  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**Reviewed branch HEAD:** eab8fa5f7ffd86d5e0b9c03ea932924a394c73ee  
**Disposition:** exact-head source/test/preview inventory only. No source/test edits, checker/test execution, CI, browser, device or external actions.

## Scope and result

This audit covers automatic external resource loading, separate from the prior navigation and form-submission audits (Units 188–190). A page can cause outbound requests by loading media, embedded objects, SVG references or CSS resources, without using the already-audited navigation/form surfaces.

The checker currently rejects external `<script src>` and `<link>`/`<img>`/`<iframe>` references. It does not provide a general guard for other resource-bearing markup or CSS resource syntax. Candidate surfaces include `video`, `audio`, `source`, `track`, `object`, `embed`, SVG `image`/`use`, `input type=image`, `srcset`, media `poster`, object `data`, and CSS `@import`/`url()`/image-set. Depending on the element and attribute, a browser may fetch the referenced resource automatically when parsing or rendering the document.

This is a checker-coverage gap against the preview's no-external-assets boundary, not evidence of current egress. The current preview has no resource-bearing source/href/src/srcset/poster/data attributes, no SVG resource elements, no CSS `@import`, `url()`, `image-set()` or `src()`, and no video/audio/source/track/object/embed elements. It has one inline script, one inline style block, and the expected local file-picker input.

## Exact source and test pins

| File | Blob SHA |
|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` |

## Source-grounded observations

1. The checker has a dedicated external-script guard and a separate asset predicate limited to `link`, `img` and `iframe` elements carrying `src` or `href`.
2. That asset predicate does not cover media/embedded/SVG resource elements, `srcset`, `poster`, object `data`, or CSS resource directives/functions.
3. The focused test file has 252 `test_*` methods by static count. The direct external-resource fixtures cover an external script and linked asset; there is no dedicated fixture for the additional element/attribute/CSS surfaces listed here.
4. The current preview has no candidate external resource-loading markup or CSS resource expression. Its inline CSS and inline script are local.
5. SECURITY.md describes outbound network restriction as a future execution-environment requirement. That broader host requirement is not proof of browser-page egress control and is not treated as implementation authorization here.

## M191-01 — proposed bounded regression delta

**Classification:** potential checker coverage gap against the existing no-external-assets preview boundary; owner-gated checker/test proposal only.

First make the checker's intended resource grammar explicit. If the contract is that the static preview must not load external resources, add mutation tests for representative fetch-capable surfaces, each using a harmless `https://example.invalid/resource` fixture and never loading it:

- Media/embedded markup: `video[src]`, `audio[src]`, `source[src]`, `track[src]`, `object[data]`, and `embed[src]`.
- Image variants: `img[srcset]`, `video[poster]`, and `input[type=image][src]`.
- SVG references: external `image[href]` and `use[href]` (including `xlink:href` if the intended markup grammar permits it).
- CSS resources: external `@import`, `url()`, and `image-set()` in style blocks and style attributes.

Keep positive controls for local fragment references and non-fetching values only if the chosen policy intends to permit them. Do not claim all URL-looking strings are fetches; classify attributes/functions by element/context. Avoid an unbounded "reject every href/src" expression that would accidentally conflate the navigation cases in Unit 190 with resource loading. The checker is static regex-based validation, not a full HTML/CSS parser or browser isolation boundary.

No external URL is opened or requested by these proposed tests. Do not add resource-loading UI, remote dependencies, CSP/origin decisions, or runtime/provider behavior. Units 188–190 remain separate navigation/form audits.

## Evidence and limits

- **VERIFIED (source inspection):** exact checker/test/preview/SECURITY pins; current checker resource predicate is limited to script and link/img/iframe; current preview has none of the additional resource constructs listed above.
- **VERIFIED (test inspection):** 252 statically counted test methods; external-resource tests cover script and linked-asset cases, with no focused media/SVG/CSS-resource mutation matrix.
- **INFERRED:** the uncovered resource-bearing constructs can initiate browser resource requests in applicable contexts; proposed fixtures would pin the intended no-external-resource contract.
- **NOT RUN:** checker, Python tests, CI, browser, runtime, accessibility, security, provider and device validation.
- **UNCHANGED:** no source/test/HTML changes; G2 implementation remains unauthorized. Issue #1 remains OPEN with seven unchecked acceptance criteria; WP-09 remains BLOCKED.

**Unit 191 result:** distinct automatic external-resource loading coverage gap recorded. Next: Unit 192, refresh the live queue and continue exact-head helper/checker inventory without duplicating M135–M191.
