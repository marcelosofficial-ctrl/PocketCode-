# G2 — mobile preview declarative-navigation markup audit

**Unit:** 190  
**Date:** 2026-12-09  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**Reviewed branch HEAD:** `46e3c08fb98569f79a72fba90ffd830d7e224a54`  
**Disposition:** exact-head source/test inventory only. No source/test edits, checker/test execution, CI, browser, device or external actions.

## Scope and result

This audit covers declarative HTML document-navigation markup omitted by the earlier checker reviews: automatic refresh redirects and navigable anchors. It is distinct from Unit 188's script-driven popup/location APIs and Unit 189's form-submission mechanisms.

The checker rejects external `<script src>` and `<link>`/`<img>`/`<iframe>` asset references, but its asset rule does not include `<a>`. It has no rule for `<meta http-equiv="refresh">` or `<base href>`. A future anchor can navigate when activated; a refresh directive can redirect without user activation. A base URL can change resolution of later relative navigation destinations. These are potential navigation surfaces, not proof of current data egress.

The current preview contains none of these constructs. The focused tests do not contain refresh, anchor-navigation or base-URL regression fixtures. The single `href` occurrence in the test file belongs to an existing external stylesheet-link fixture, not an anchor.

## Exact source and test pins

| File | Blob SHA |
|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |

## Source-grounded observations

1. The external-asset predicate matches `link`, `img` and `iframe` elements with `src` or `href`; it does not match anchor elements.
2. No checker predicate inspects `meta http-equiv=refresh`, anchor `href`, or `base href`.
3. The focused test file has 252 `test_*` methods by static count. No method name or fixture exercises meta refresh, anchor navigation, or base URL behavior. Its lone `href` fixture tests an external `link rel="stylesheet"`.
4. The current HTML has no anchor, base element, refresh directive, or href attribute.
5. Unit 188 reviewed script navigation; Unit 189 reviewed form submission. This audit is limited to declarative markup navigation and does not repeat either surface.

## M190-01 — proposed bounded regression delta

**Classification:** potential checker coverage gap against the preview's no-navigation/no-egress posture; owner-gated checker/test proposal only.

Before implementation, define whether the checker should reject all navigable anchors or only external destinations. Then add independent mutation tests for:
- A `meta http-equiv="refresh"` directive targeting an external URL, including immediate and delayed forms.
- An anchor with an external absolute URL and a protocol-relative URL; keep activation hypothetical and never open the destination.
- A `base href` that changes the resolution of a relative anchor destination, if base elements are in the prohibited preview grammar.
- Harmless destinations such as `https://example.invalid/`; no browser navigation or request should be performed.

Do not silently broaden this into a general HTML parser or claim regex checks prove browser isolation. If a blanket no-navigation contract is intended, encode that explicitly and test its boundary; otherwise specify same-document fragments and benign links as controls. Do not add navigation UI, external links, or a transport. Script APIs and form submission remain covered by their separate prior audits.

## Evidence and limits

- **VERIFIED (source inspection):** exact checker/test/HTML pins; external asset matcher excludes anchors; no refresh/base/anchor guard; current HTML contains none of the audited constructs.
- **VERIFIED (test inspection):** 252 statically counted test methods; no refresh/anchor/base regression fixture; one `href` fixture is an external stylesheet link.
- **INFERRED:** a future refresh directive can navigate without activation; a future anchor can navigate on activation; a base element can change relative destination resolution.
- **NOT RUN:** checker, Python tests, CI, browser, runtime, accessibility, security, provider and device validation.
- **UNCHANGED:** no source/test/HTML changes; G2 implementation remains unauthorized. Issue #1 remains OPEN with seven unchecked acceptance criteria; WP-09 remains BLOCKED.

**Unit 190 result:** distinct declarative-navigation markup coverage gap recorded. Next: Unit 191, refresh the live queue and continue exact-head public-helper/checker inventory without duplicating M135–M190.
