# Unit 207 — mobile-preview indirect forbidden-API invocation audit

**Date:** 2026-12-10  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**Reviewed branch HEAD:** 3390b5be333afbf6a2a09c34b57e7b82d60e56b4  
**Disposition:** exact-head static source/test inventory only. No checker/test edits, test execution, CI, browser, device or external actions.

## Scope and separation

This pass checks a distinct JavaScript invocation form in the mobile-preview checker's inline-script guard: invoking a forbidden API function through Function.prototype.call/apply or Reflect.apply rather than the direct call syntax the current regular expressions expect.

This is separate from:
- U197 literal computed-property invocation (for example, window["fetch"](...));
- U198 acquiring a forbidden function through an alias and invoking the alias later;
- U202 indirect Worker construction through aliases, computed properties and Reflect.construct.

U207 concerns the invocation operation itself while retaining a direct reference to the forbidden API. It does not repeat those earlier syntax/data-flow boundaries.

## Exact source pins

| File | Blob SHA | Inspection |
|---|---|---|
| scripts/check_mobile_prototype.py | c001976cca4e243d762e4fc3274d3f0cc6556890 | FORBIDDEN_SCRIPT and check_html() |
| scripts/test_check_mobile_prototype.py | 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6 | 252 statically counted test_* methods |
| prototypes/mobile-runner/index.html | ea4715d92c53825e835a54dda21828206e8f2946 | current inline-script inventory |
| SECURITY.md | e4009c48bd474b1106e253ea25f1f2fb769f3d7a | outbound-network design requirement |

The current branch HEAD is 3390b5be333afbf6a2a09c34b57e7b82d60e56b4. The checker, focused tests, preview and SECURITY pins above remain the source baseline; this pass did not change them.

## Verified source observations

1. FORBIDDEN_SCRIPT uses direct-invocation regular expressions for fetch, sendBeacon, navigator.clipboard.read()/readText() and document.write(). Examples include \bfetch\s*\(, \bsendBeacon\s*\(, navigator\.clipboard\.read(?:Text)?\s*\( and document\.write\s*\(.
2. The checker applies these finite text patterns to extracted inline script blocks. It does not parse JavaScript call expressions or resolve the target function passed to Function.prototype.call/apply or Reflect.apply.
3. A direct reference followed by .call(, .apply( or passed as the first argument to Reflect.apply( does not have the direct identifier/property-plus-parenthesis shape required by those invocation-specific patterns.
4. The focused test file contains 252 test_* methods. Static inspection found no .call(, .apply(), Reflect.apply or Function.prototype.call/apply fixture in the checker, focused tests or current preview.
5. Existing tests include a direct fetch mutation and a clipboard-read mutation. The focused file contains no direct sendBeacon or document.write text occurrence and no indirect-call fixture for these APIs.
6. The current preview contains no call/apply/Reflect.apply invocation. Its permitted clipboard write remains the fixed-sample navigator.clipboard.writeText(sample.value) path; this audit does not propose changing that allowance.
7. Some forbidden APIs, such as XMLHttpRequest, WebSocket and EventSource, are matched by broad identifier patterns rather than only direct-call syntax. U207 does not claim those identifier guards have the same specific gap.

## Finding — invocation indirection is outside direct-call patterns

**VERIFIED:** the current checker patterns require direct invocation syntax for the API families listed above and contain no call/apply/Reflect.apply-specific rule.

**INFERRED:** the following inert source mutations do not match those direct-call patterns even though they invoke the same forbidden functions:

- fetch.call(globalThis, "/unexpected")
- fetch.apply(globalThis, ["/unexpected"])
- navigator.sendBeacon.call(navigator, "/unexpected", payload)
- navigator.clipboard.readText.call(navigator.clipboard)
- Reflect.apply(fetch, globalThis, ["/unexpected"])
- Reflect.apply(document.write, document, ["unexpected"])

Function.prototype.call/apply invoke the referenced function with an explicit receiver and arguments; Reflect.apply provides the equivalent reflective invocation operation. These forms can therefore reach the same browser API without the direct-call token sequence inspected by the checker. The examples are source strings only; none was executed.

This is a bounded static-checker coverage gap, not evidence of current-preview egress, browser network access, or a complete exploit. The current preview contains none of these forms. Regex-based checking cannot establish complete JavaScript mediation, and this audit does not claim completeness for aliases, computed properties, arbitrary reflection, destructuring or other syntax.

## M207-01 — proposed bounded regression delta (owner-gated)

If the preview contract continues to prohibit these API operations, add inert checker mutation fixtures for:
1. direct fetch.call() and fetch.apply();
2. receiver-bound navigator.sendBeacon.call();
3. receiver-bound navigator.clipboard.readText.call();
4. Reflect.apply(fetch, ...) and Reflect.apply(document.write, ...).

Each fixture should inject source text only, use harmless fixed destinations such as https://example.invalid/, and assert rejection without executing a request or invoking the browser API. Keep the unmodified preview as a positive control. Preserve the existing allowed fixed-sample clipboard write and assert it remains exactly scoped to sample.value.

Do not ban every .call() or .apply() indiscriminately; ordinary application code may use them. Define a deliberately bounded set of forbidden function references and invocation forms. Do not represent a few regex fixtures as comprehensive JavaScript security analysis. If the narrow policy cannot be implemented without broad false positives, record the limitation and seek an owner decision on a bounded parser strategy.

**Owner gate:** M207-01 is a proposal only. It does not authorize checker/test edits, broaden Slice 1, select a runtime/provider/host/transport/origin, or permit any external action.

## Evidence and limits

- **VERIFIED:** branch HEAD and exact blob pins; direct-call regex shapes; 252 focused test methods; no call/apply/Reflect.apply fixture in checker/tests/current preview; no such invocation in current preview.
- **INFERRED:** the listed direct-reference call/apply/Reflect.apply mutations evade the current invocation-specific regex patterns.
- **NOT RUN:** checker, Python tests, CI, browser, network observation, JavaScript parser, accessibility, device, runtime, provider or host validation.
- **UNCHANGED:** no source, test, preview, SECURITY, runtime, provider, host, storage, transport, origin or deployment edits; no spend, account creation, provider workload, external submission or data sharing.
- **GATE:** G2 implementation remains unauthorized; M207-01 is owner-gated. Issue #1 remains OPEN with seven unchecked acceptance criteria; WP-09 remains BLOCKED.

**Unit 207 result:** a distinct indirect-invocation checker gap is documented. Next: Unit 208 — refresh the live queue and inspect a separate unreviewed boundary without implementing owner-gated proposals.
