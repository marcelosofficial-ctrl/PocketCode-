# Unit 201 — mobile preview hyperlink ping egress audit

**Status:** DONE — exact-head static source/test inventory only  
**Date:** 2026-12-09  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `5f2ba3305ac441675168802e7dc80e7e47a28d61`

## Scope

This pass examines the HTML hyperlink-auditing `ping` attribute on anchors and area elements. When a user activates a hyperlink carrying one or more ping URLs, the browser can send separate POST requests to those endpoints. This is distinct from the navigation destination itself, script navigation (U188), general declarative navigation markup (U190), automatic resource loads (U191), and nested iframe documents (U200).

## Exact source pins

| File | Blob SHA |
|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` |

## Verified observations

1. The checker extracts inline script blocks for its forbidden API scan and separately checks external scripts, selected external asset elements, download attributes and other structural conditions.
2. There is no checker rule for the HTML `ping` attribute. The checker has no general anchor/area attribute policy; its external asset predicate covers link/img/iframe with src/href only.
3. The focused tests contain no `ping` attribute fixture or hyperlink-auditing test. The two case-insensitive textual matches for the substring "ping" are incidental words, not references to the HTML attribute.
4. The current preview contains no anchor or area element and no `ping` attribute.
5. U190 discussed anchor navigation on activation but did not audit the separate hyperlink-auditing request mechanism. A ping endpoint is not merely the link's navigation destination: it is a separate reporting request associated with activation.

This is a checker-coverage gap against a strict no-egress preview contract, not evidence of current preview behavior, a current request, or user data transfer.

## M201-01 — bounded, owner-gated proposal

If the static preview contract prohibits outbound requests, reject `ping` attributes on both `a` and `area` elements, independently of any decision about whether same-document or external navigation links are permitted. Add inert mutation fixtures for:
- An anchor with a harmless `href` and a `ping` endpoint.
- An area element with a harmless `href` and a `ping` endpoint.
- Multiple whitespace-separated ping endpoints.
- Case-insensitive attribute spelling and both quote styles, within the checker’s declared markup grammar.

Use reserved `example.invalid` destinations in text fixtures only. Do not activate a link, instantiate a browser page, send a request, or test delivery behavior. Keep positive controls for anchors without ping only if the owner-approved navigation policy permits them.

The checker remains a static text/regex validator, not a browser egress sandbox or complete HTML parser. If its policy is instead to allow user-activated hyperlink auditing, that is an explicit owner decision because it authorizes a browser-generated outbound request separate from navigation.

**Owner gate:** checker/test change only; this audit does not authorize G2 implementation. M201-01 remains a proposal.

## Evidence and limits

- **VERIFIED:** exact branch and source pins; no checker ping-attribute guard; no ping fixture; current preview contains no anchor/area/ping.
- **INFERRED:** a future hyperlink carrying ping endpoints can generate separate browser POST requests when activated, bypassing a policy that only considers navigation destinations and script API calls.
- **NOT RUN:** checker, Python tests, CI, browser, request delivery, JavaScript, device, runtime, provider, storage or host validation.
- **UNCHANGED:** no checker/test/preview/SECURITY/runtime/provider/storage/transport/origin/host edits; no owner decision, spend or external action.
- Issue #1 remains OPEN with seven unchecked acceptance criteria; WP-09 remains BLOCKED; G2 implementation remains unauthorized.

**Unit 201 result:** recorded the distinct hyperlink-auditing request surface. Next: Unit 202, refresh the live queue and inspect another unreviewed boundary without repeating U188–U201.
