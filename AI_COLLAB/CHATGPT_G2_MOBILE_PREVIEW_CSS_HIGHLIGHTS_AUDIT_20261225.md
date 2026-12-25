# Unit 292 — CSS.highlights boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the CSS Custom Highlight API. `CSS.highlights` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize highlight ranges.

`CSS.highlights.set(name, highlight)` lets script apply a named highlight to a `Range`. That can restyle text after the static checks have passed. It is distinct from the static style block and from `adoptedStyleSheets`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `CSS.highlights` was re-scanned on 2026-12-25 and remains absent. The prior `adoptedStyleSheets` unit does not cover this API.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `CSS.highlights` or `Highlight` pattern. The checker requires specific static layout strings. Those checks read the file text. They do not watch highlights applied later.
2. The test module has no CSS.highlights fixture. Not a test run.
3. The preview script does not access `CSS.highlights`.
4. `SECURITY.md` does not define a custom-highlight policy.

**VERIFIED:** no `CSS.highlights` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `CSS.highlights.set(...)` call in inline script is not covered by a highlight prohibition. The static layout checks can still fail if the required CSS strings are removed from the file. No claim covers `::highlight` rules or indirect paths.

## Boundary and threat considerations

The relevant surface is `CSS.highlights.set(name, new Highlight(range))`. A script can highlight (and therefore restyle via `::highlight`) the boundary text or the disabled Run explanation. The preview's safety argument depends on that text remaining visibly as written.

Custom highlights stay outside Slice 1. A future proposal must separately name which highlights are allowed and how the required layout strings remain in force. Do not treat the static CSS checks as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M292-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `CSS.highlights` or `Highlight`.
- Add an inert fixture that creates a Highlight without applying it to required text.
- Keep a positive control that the existing static style block remains allowed.
- State that lexical checks do not cover `::highlight` CSS or indirect paths.

M292-01 does not authorize checker or test edits, custom highlights, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `CSS.highlights` absence.
- **INFERRED:** no custom-highlight-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, highlight, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M292-01 remains owner-gated.

**Unit 292 result:** a distinct `CSS.highlights` boundary is documented. Do not implement M292-01 without owner approval.
