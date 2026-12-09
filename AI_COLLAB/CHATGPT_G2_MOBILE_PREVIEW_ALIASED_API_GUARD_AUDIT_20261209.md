# Unit 198 — mobile preview aliased forbidden-API guard audit

**Status:** DONE — exact-head static source/test inventory only  
**Date:** 2026-12-09  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `2ea21fa293f1de48c52b02e8d15923fce6b4b44a`

## Scope and separation

This audit checks whether the mobile-preview inline-script guard can miss forbidden API use when an API function is first assigned or bound to another identifier and that alias is invoked later. This is distinct from U197's literal computed-property syntax: the examples below use ordinary dot/direct property references but separate acquisition from invocation. It is also distinct from U174's indirect mutation of the sample-handoff value.

## Exact source pins

| File | Blob SHA |
|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` |

The focused suite contains 252 statically counted `test_*` methods (the count recorded by U197; current test blob is unchanged). Branch HEAD is docs-only relative to these pins.

## Verified source facts

1. `check_html()` extracts inline script blocks and applies `FORBIDDEN_SCRIPT` regular expressions to their combined text.
2. Invocation-specific patterns include `\\bfetch\\s*\\(`, `\\bsendBeacon\\s*\\(`, `navigator\\.clipboard\\.read(?:Text)?\\s*\\(`, and `document\\.write\\s*\\(`. These patterns recognize direct calls but do not perform JavaScript binding or data-flow analysis.
3. Focused tests include direct network and clipboard-read mutations, but no test binds one of these function references to a different local identifier and invokes the alias.
4. The current preview script uses none of the candidate forbidden APIs through an alias. Its permitted clipboard write remains a direct `navigator.clipboard.writeText(sample.value)` call, separately constrained to the fixed sample; this audit does not propose changing that rule.

## Finding — function aliases can separate API reference from invocation

**INFERRED checker gap:** The checker does not track function references or aliases across assignments, destructuring, or `.bind()`. Representative mutations that avoid the current invocation regex shapes include:

- `const request = fetch; request("/unexpected");`
- `const beacon = navigator.sendBeacon.bind(navigator); beacon("/unexpected", payload);`
- `const read = navigator.clipboard.readText.bind(navigator.clipboard); read();`
- `const write = document.write.bind(document); write("unexpected");`

In each case, the forbidden API reference is not immediately followed by the call parenthesis required by the corresponding regex; the later invocation uses a different identifier. Binding the receiver in the latter examples avoids relying on detached-method receiver behavior. These are illustrative static mutations, not observed preview behavior.

The gap is bounded to invocation-specific API patterns. Other checker patterns that independently match an API identifier (for example `XMLHttpRequest` or `localStorage`) are not shown to be bypassed by this finding. Nor does this audit claim that all aliasing, reflection, minification or JavaScript control-flow can be exhaustively recognized with regular expressions.

## Bounded regression proposal

**M198-01 — owner-gated only:** add focused mutation fixtures for a direct global alias and receiver-bound aliases of `sendBeacon`, clipboard `readText`, and `document.write`. Each mutation should be rejected while the unmodified preview remains accepted. Preserve the existing positive assertion that the fixed-sample clipboard write is allowed only as `navigator.clipboard.writeText(sample.value)`; do not broaden clipboard permissions.

If a regex-only approach cannot reliably recognize aliases without broad false positives, document that limitation and request an owner decision on a bounded parser/analysis strategy. Do not claim comprehensive mediation based on a handful of patterns.

## Evidence classification and boundaries

- **VERIFIED:** branch HEAD and exact source pins; regex-only inline-script scanning; invocation-specific patterns; focused suite has direct-call fixtures but no alias-binding fixture; current preview contains no candidate alias usage.
- **INFERRED:** the four alias mutations evade the current invocation-specific regexes.
- **NOT RUN:** checker, Python tests, CI, browser, JavaScript parser, device, runtime, provider, storage or host validation.
- **UNCHANGED:** no source/test/preview/security/runtime/provider/storage/transport/origin/host edits; no owner decision, implementation authorization, spend or external action.
- Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED; G2 implementation remains unauthorized.

**Unit 198 result:** completed a distinct static-checker alias/data-flow coverage audit. M198-01 is a bounded owner-gated regression proposal. Next: Unit 199, refresh queue and inspect a different unreviewed boundary without duplicating U176–U198.
