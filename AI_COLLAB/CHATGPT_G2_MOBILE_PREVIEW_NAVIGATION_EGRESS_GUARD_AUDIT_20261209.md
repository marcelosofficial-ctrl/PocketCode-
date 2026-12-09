# G2 — mobile preview navigation-egress checker coverage audit

**Unit:** 188  
**Date:** 2026-12-09  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**Reviewed source checkpoint:** 15dd5b9d3e0ad5da451549d64972e0394bb1daed  
**Disposition:** exact-head source/test inventory only. No source/test edits, checker/test execution, CI, browser, device or external actions.

## Scope and result

This pass checks a distinct egress surface in the Slice 1 static mobile-preview checker: script-driven top-level navigation and popup creation. The existing checker rejects a broad set of network APIs and externally loaded script/asset references, but its inline-script forbidden-pattern list does not cover navigation primitives such as window.open(...), location.assign(...), location.replace(...) or assignment to location.href.

Those APIs can navigate to an external origin. If a future change places draft or inventory-derived values into a URL, navigation can disclose them even without calling fetch, XHR, sendBeacon or another explicitly blocked transport. This is a checker coverage gap, not evidence of current preview egress: the current HTML contains no matching navigation call or location assignment.

## Exact source and test pins

| File | Blob SHA |
|---|---|
| scripts/check_mobile_prototype.py | c001976cca4e243d762e4fc3274d3f0cc6556890 |
| scripts/test_check_mobile_prototype.py | 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6 |
| prototypes/mobile-runner/index.html | ea4715d92c53825e835a54dda21828206e8f2946 |
| SECURITY.md | e4009c48bd474b1106e253ea25f1f2fb769f3d7a |

## Source-grounded observations

1. FORBIDDEN_SCRIPT includes fetch, XMLHttpRequest, WebSocket, EventSource, sendBeacon, WebTransport, RTCPeerConnection, dynamic code/import, worker, file-read and persistence patterns. It does not include the navigation APIs in scope here.
2. check_html() applies those patterns to concatenated inline script blocks. Separate markup checks reject external script loading and external link/image/iframe assets; neither check catches a script that constructs a destination and navigates to it.
3. The focused suite has test_rejects_network_access, which injects fetch('/execute'), but no corresponding popup or location-navigation mutation test.
4. The current index.html has no window.open, location.assign, location.replace or location.href navigation use. Its existing clipboard write is the documented user-triggered copy of the fixed generic sample.
5. SECURITY.md requires outbound network restriction by default for any future public execution environment. That is a broader future-host requirement, not proof that the static preview checker alone can enforce browser egress.

## M188-01 — proposed narrow regression delta

**Classification:** existing no-egress preview boundary; test/checker proposal only, requires explicit G2 implementation authorization.

Add mutation regressions that inject each of the following into an inline script and require check_html() to reject it:

- window.open(externalUrl);
- location.assign(externalUrl) and location.replace(externalUrl);
- assignment to location.href (including the window.location.href spelling).

Use a harmless fixed https://example.invalid/ destination in fixtures. One test should include a draft-derived query value to make the potential disclosure path explicit, but must not execute it. Keep detection scoped to navigation operations rather than rejecting benign reads of the current location. The exact regex/lexer strategy is an implementation choice for the authorized checker change; do not claim regex alone is a complete JavaScript security parser.

This proposal does not alter the current UI, add navigation, select a transport, or establish browser isolation. HTML form submission, meta refresh and other navigation mechanisms are outside this unit's bounded script-API audit and may be assessed separately if the checker contract requires them.

## Evidence and limits

- **VERIFIED (source inspection):** exact branch/source/test pins above; listed transport patterns and absence of navigation patterns; current HTML contains no navigation API use.
- **VERIFIED (test inspection):** direct fetch mutation exists; navigation mutation cases are absent from the focused test file.
- **INFERRED:** the proposed cases would pin the existing no-egress preview boundary against these navigation regressions.
- **NOT RUN:** checker, Python tests, CI, browser, runtime, accessibility, security, provider and device validation.
- **UNCHANGED:** no source/test/HTML changes; no G2 implementation permission inferred. Issue #1 remains OPEN with seven unchecked acceptance criteria. WP-09 remains BLOCKED.

**Unit 188 result:** distinct script-navigation egress guard gap recorded. Next: Unit 189, refresh the queue and continue exact-head public-helper/checker inventory without duplicating M135–M188.
