# Unit 197 — mobile preview computed-property API guard audit

**Status:** DONE — exact-head static source/test inventory only  
**Date:** 2026-12-09  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `224aadbf8d5b80476e8c30436014e1185463842e`

## Scope and separation

This audit examines whether the mobile-preview checker's inline-script forbidden-API patterns can be bypassed by literal computed-property invocation. It is distinct from the missing API families audited in U176–U196: the concern here is alternate JavaScript syntax for APIs already intended to be forbidden, not another browser capability.

## Exact source pins

| File | Blob SHA |
|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |

The focused suite contains 252 statically counted `test_*` methods. The reviewed branch HEAD is docs-only relative to the U195 audit source pins; the checker, tests and preview remain unchanged.

## Verified source facts

1. The checker scans inline script text with regular expressions. Its `FORBIDDEN_SCRIPT` includes invocation patterns such as `\bfetch\s*\(`, `\bsendBeacon\s*\(`, `navigator\.clipboard\.read(?:Text)?\s*\(`, and `document\.write\s*\(`.
2. The invocation patterns assume dot/direct identifier syntax. The focused tests exercise direct `fetch(...)`, `navigator.clipboard.readText()`, `document.write(...)`-adjacent patterns where present, but contain no literal computed-property invocation fixture for these APIs.
3. The current preview HTML contains no computed-property invocation of the candidate APIs. The existing fixed-sample clipboard write remains separately constrained by checker logic to `sample.value`; this audit does not propose weakening or changing it.

## Finding — literal computed-property calls bypass invocation-specific regexes

**INFERRED checker gap:** JavaScript permits equivalent property invocation through bracket notation. For example:
- `window["fetch"]("/unexpected")` does not match the current `fetch\s*\(` pattern because the string token is followed by a quote/bracket before the opening parenthesis.
- `navigator["sendBeacon"]("/unexpected", payload)` similarly bypasses the `sendBeacon\s*\(` pattern.
- `navigator.clipboard["readText"]()` bypasses the dotted `navigator\.clipboard\.readText\s*\(` shape.
- `document["write"]("...")` bypasses the dotted `document\.write\s*\(` shape.

This is a static-pattern limitation, not evidence that the current preview contains these calls or that arbitrary computed expressions are exhaustively detectable with regex. The checker already catches some API identifiers independent of invocation syntax (for example bare `localStorage` and `XMLHttpRequest` tokens); the finding is specifically about invocation patterns whose regex requires adjacent dot/name and parenthesis.

## Bounded regression proposal

**M197-01 — owner-gated only:** add one mutation fixture per representative invocation family:
- `window["fetch"]("/unexpected")`;
- `navigator["sendBeacon"]("/unexpected", payload)`;
- `navigator.clipboard["readText"]()`;
- `document["write"]("unexpected")`.

Each mutation should be rejected while the unmodified preview remains accepted. Keep the existing fixed-sample clipboard-write behavior accepted and continue asserting that the only write is `navigator.clipboard.writeText(sample.value)`. If the chosen regex strategy cannot safely cover bracket notation without false positives, record that limitation and prefer a narrowly bounded lexical/static parser decision rather than claiming exhaustive API mediation.

## Evidence classification and boundaries

- **VERIFIED:** exact branch/source pins; checker uses regex scanning over inline script; the four direct-call regex shapes; no computed-property API calls in current preview; 252 static test-method count.
- **INFERRED:** the four literal bracket-notation mutations evade the corresponding invocation-specific regex patterns.
- **NOT RUN:** checker, Python tests, CI, browser, JavaScript parser, device, runtime, provider, storage or host validation.
- **UNCHANGED:** no source/test/preview/security/runtime/provider/storage/transport/origin/host edits; no owner decision, implementation authorization, spend or external action.
- Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 197 result:** completed a distinct static-checker syntax-coverage audit. M197-01 is a bounded owner-gated regression proposal. Next: Unit 198, refresh queue and inspect a different unreviewed boundary without duplicating U176–U197.
