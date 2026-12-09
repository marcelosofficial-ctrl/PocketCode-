# G2 — mobile preview form-submission egress checker coverage audit

**Unit:** 189  
**Date:** 2026-12-09  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**Reviewed source checkpoint:** 197996ee355ee6e872380ae7353f03afc2109078  
**Disposition:** exact-head source/test inventory only. No source/test edits, checker/test execution, CI, browser, device or external actions.

## Scope and result

This audit follows the Unit 188 navigation-egress review but covers a separate browser submission surface: HTML forms and form-associated submit controls. Unit 188 explicitly excluded form submission from its bounded script-navigation API inventory.

The mobile-preview checker rejects external script and asset references and a list of inline-script network/persistence APIs. It does not reject form elements, form `action` destinations, submitter `formaction` overrides, or script-driven form submission APIs. A future form added to this intake page could send entered data or metadata to a remote endpoint through ordinary browser form navigation without using fetch/XHR/beacon. Form submission can also navigate the current document, so a blanket no-form rule is consistent with this preview's stated no-network/no-submission scope.

This is a checker coverage gap, not evidence of current egress: the current preview contains no form element, `action`/ `formaction` attribute, `requestSubmit()` or `submit()` call.

## Exact source and test pins

| File | Blob SHA |
|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |

## Source-grounded observations

1. `FORBIDDEN_SCRIPT` covers fetch, XHR, WebSocket, EventSource, sendBeacon, WebTransport, peer connections, workers, dynamic code/import, file reads, persistence and selected DOM-writing APIs. It has no form-submission or form-construction patterns.
2. `check_html()` rejects external script loading, external link/image/iframe assets, download attributes and enabled-looking Run controls. It does not inspect `form`, `action` or `formaction` markup.
3. The focused checker test file has 252 `test_*` methods by static count. It contains no form/action/formaction/requestSubmit/submit mutation fixture or assertion.
4. The current preview HTML contains none of those form/submission constructs. It uses explicit user-triggered clipboard write only for the fixed generic sample; that is an existing, separately constrained action.
5. Unit 188 covered script-driven popup and location navigation APIs. This audit is distinct: it covers declarative form submission, submitter destination overrides and the form submission methods, which were explicitly out of that unit's scope.

## M189-01 — proposed narrow regression delta

**Classification:** existing no-submission/no-egress preview boundary; test/checker proposal only, requires explicit G2 implementation authorization.

Add focused mutation regressions requiring `check_html()` to reject:

- A form element with an external `action` and GET or POST method.
- A form element with omitted `action` (the page's no-submission contract does not need native form submission at all).
- A submit button/input with an external `formaction` override.
- An inline-script-created form whose action is set and which is submitted through `submit()` or `requestSubmit()`.

Use `https://example.invalid/collect` as a harmless fixture destination; never execute a submission. Keep the checker rule narrow to form submission/construction rather than rejecting benign form-related words in prose. Test markup and script mutation cases separately so a failure identifies which boundary regressed.

The implementation should explicitly document the checker's static-analysis limits. Regex checks are not a complete JavaScript parser and do not prove browser isolation. Do not add a form to the current UI, introduce a network path, or select a transport. Other browser navigation mechanisms remain outside this unit unless separately audited.

## Evidence and limits

- **VERIFIED (source inspection):** exact branch/source/test/HTML pins above; no form-submission guard in checker; current HTML contains no form or submission construct.
- **VERIFIED (test inspection):** focused test file has 252 statically counted test methods and no form-submission mutation case.
- **INFERRED:** proposed cases would pin the existing no-submission preview boundary against declarative and script-created form regressions.
- **NOT RUN:** checker, Python tests, CI, browser, runtime, accessibility, security, provider and device validation.
- **UNCHANGED:** no source/test/HTML changes; no G2 implementation permission inferred. Issue #1 remains OPEN with seven unchecked acceptance criteria. WP-09 remains BLOCKED.

**Unit 189 result:** distinct form-submission egress guard gap recorded. Next: Unit 190, refresh the live queue and continue exact-head public-helper/checker inventory without duplicating M135–M189.
