# Unit 200 — mobile preview iframe srcdoc nested-document audit

**Status:** DONE — exact-head static source/test inventory only  
**Date:** 2026-12-09  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `19a9f142c4c50ce2214d19705254cfa01f4a8b45`

## Scope

This audit checks whether the mobile-preview static checker accounts for an iframe's `srcdoc` attribute, which supplies a nested HTML document directly in markup. This is distinct from U188–U190 navigation/form surfaces, U191 external resource loading, U196 cross-context messaging, U197 computed-property calls, U198 API aliases and U199 event-handler attributes.

## Exact source pins

| File | Blob SHA |
|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` |

## Verified observations

1. The checker extracts apparent `<script>...</script>` blocks from the outer source string and applies `FORBIDDEN_SCRIPT` to those extracted bodies.
2. Its embedded-resource predicate names `link`, `img` and `iframe`, but only when the tag has a `src` or `href` attribute. It has no predicate for `srcdoc`, nor a blanket iframe prohibition.
3. The checker, focused test file and current preview each contain zero occurrences of the literal `srcdoc`. The focused test file has 252 statically counted test methods and no iframe/srcdoc fixture. The current preview contains no iframe.
4. A future `iframe srcdoc` can carry a nested HTML document. HTML character references in the outer attribute can encode nested markup so a raw outer-source script-block scan does not constitute parsing or validation of the decoded nested document. The checker does not currently reject that attribute.
5. This is a static checker coverage gap, not evidence of current preview behavior, active nested content, or observed network activity. No browser execution was performed.

## M200-01 — bounded, owner-gated proposal

If the preview contract is to contain no nested browsing contexts, reject iframe elements outright and add static mutation fixtures for:
- An iframe with a plain `srcdoc` value containing harmless nested markup.
- An iframe whose `srcdoc` value uses HTML character references to represent a nested script element and a representative forbidden API token.
- Case-insensitive tag/attribute spelling and both supported attribute quote styles, if retained by the chosen markup grammar.

Keep fixtures inert: never create an iframe, load a URL, execute nested script, or dispatch an event. If any iframe is intended to be allowed, define its exact sandbox and nested-document policy first; do not treat a raw regex over the outer HTML as an HTML parser or nested-document security boundary. Preserve the current no-iframe preview.

**Owner gate:** checker/test change only; this audit does not authorize G2 implementation. M200-01 remains a proposal.

## Evidence and limits

- **VERIFIED:** exact branch and source pins; checker predicate scope; zero literal `srcdoc` occurrences in checker/tests/preview; 252 focused test methods; no iframe in current preview.
- **INFERRED:** encoded nested markup in a future `srcdoc` attribute is outside the checker's explicit iframe-resource rule and is not reliably mediated by outer script-block extraction.
- **NOT RUN:** checker, Python tests, CI, browser, JavaScript, device, runtime, provider, storage or host validation.
- **UNCHANGED:** no checker/test/preview/SECURITY/runtime/provider/storage/transport/origin/host edits; no owner decision, spend or external action.
- Issue #1 remains OPEN with seven unchecked acceptance criteria; WP-09 remains BLOCKED; G2 implementation remains unauthorized.

**Unit 200 result:** recorded a distinct nested-document markup gap. Next: Unit 201, refresh the live queue and inspect a different unreviewed boundary without repeating U176–U200.
