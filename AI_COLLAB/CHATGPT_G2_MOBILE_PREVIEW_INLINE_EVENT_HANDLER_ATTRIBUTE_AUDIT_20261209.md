# Unit 199 — mobile preview inline event-handler attribute audit

**Status:** DONE — exact-head static source/test inventory only  
**Date:** 2026-12-09  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `e2ba194c7135c5e850e6e5a0d23175eb6e6189e0`

## Scope

This audit checks whether executable JavaScript placed in HTML event-handler attributes is included in the mobile-preview checker's forbidden-script scan. This is distinct from U188's script-driven navigation APIs, U190's declarative navigation markup, U191's resource-bearing markup/CSS, and U198's aliasing inside inline script blocks.

## Exact source pins

| File | Blob SHA |
|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` |

## Verified source observations

1. `check_html()` extracts JavaScript only from `<script>...</script>` blocks using `re.findall(r"<script\\b[^>]*>(.*?)</script\\s*>", html, re.I | re.S)`, joins those blocks, and applies `FORBIDDEN_SCRIPT` to that combined string.
2. The separate markup checks cover external script `src`, selected external asset tags, download attributes, and other structural constraints. There is no check rejecting executable HTML event-handler attributes such as `onclick`, `onerror`, `onload`, `oninput` or `onchange`.
3. The focused tests contain no event-handler-attribute mutation fixture. The current preview has no HTML element with an `on...` event-handler attribute; it attaches its interactions through `addEventListener()` in the inline script.
4. Because event-handler attribute values are executable JavaScript but are not part of the extracted script-block text, placing a forbidden operation in such an attribute can evade the existing `FORBIDDEN_SCRIPT` scan. For example, a hypothetical `<img onerror="fetch('/unexpected')">` puts the call outside the scanned script text. This is a static checker coverage gap, not observed preview behavior.
5. This finding does not claim every attribute beginning with the letters `on` is executable, nor that a simple regex is a complete HTML parser. Attribute parsing, case-insensitivity, quoting, whitespace, malformed markup and namespace contexts require deliberate treatment.

## M199-01 — bounded owner-gated proposal

Add mutation fixtures that inject harmless, non-executed event-handler attributes containing representative forbidden operations, such as:
- `onclick="fetch('/unexpected')"`
- `onerror="navigator.sendBeacon('/unexpected', 'x')"`
- `onload="document.write('unexpected')"`

Require each fixture to be rejected while the unmodified preview remains accepted. Include case-insensitive attribute spelling and both quote styles only if the intended HTML grammar supports them. Do not load an image, dispatch an event, or run the attribute JavaScript in a browser as part of the static fixture.

First make the intended markup policy explicit: preferably reject all inline event-handler attributes in this static preview, rather than attempting to parse and selectively inspect arbitrary JavaScript expressions embedded in HTML. Preserve the current `addEventListener()` implementation. If the policy instead permits some inline handlers, a bounded HTML-aware parser and explicit allowed-handler contract are needed; do not imply that scanning script blocks mediates all page JavaScript.

**Owner gate:** this is a checker/test proposal only. No G2 source/test edit is authorized by this audit.

## Evidence classification and boundaries

- **VERIFIED:** branch HEAD and exact source pins; checker extracts script-block bodies before applying forbidden patterns; current checker has no inline event-handler-attribute rejection; current preview uses no such attributes and binds listeners in its script.
- **VERIFIED:** focused test source contains no event-handler-attribute mutation fixture.
- **INFERRED:** a forbidden call embedded in an event-handler attribute is outside the checker's current script-block scan and can bypass the relevant script-pattern checks.
- **NOT RUN:** checker, Python tests, CI, browser, JavaScript execution, device, runtime, provider, storage or host validation.
- **UNCHANGED:** no source/test/preview/security/runtime/provider/storage/transport/origin/host edits; no owner decision, implementation authorization, spend or external action.
- Issue #1 remains OPEN with seven unchecked acceptance criteria; WP-09 remains BLOCKED; G2 implementation remains unauthorized.

**Unit 199 result:** recorded a distinct HTML event-handler execution-surface coverage gap. M199-01 remains owner-gated. Next: Unit 200, refresh the live queue and inspect a distinct unreviewed boundary without repeating U176–U199.
