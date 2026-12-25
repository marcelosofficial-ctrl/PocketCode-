# Unit 284 — adoptedStyleSheets boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use constructable stylesheets. `adoptedStyleSheets` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize script-built stylesheets.

`new CSSStyleSheet()` plus `document.adoptedStyleSheets` replaces or extends the page's style list from script. That can hide, move, or restyle controls after the static checks have passed. It is distinct from the preview's existing static `<style>` block, and it is not the `innerHTML` sink.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview, including its static style block |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `adoptedStyleSheets` was re-scanned on 2026-12-25. `CSS.registerProperty` was also absent; that name is a separate candidate, not this unit.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `adoptedStyleSheets` or `CSSStyleSheet` pattern. The checker does require specific static layout rules, including the 560px breakpoint and visible focus. Those checks read the file text. They do not watch styles added later.
2. The test module has no adopted-stylesheet fixture. Not a test run.
3. The preview's CSS is a static style block. Script does not assign `adoptedStyleSheets`.
4. `SECURITY.md` does not define a constructable-stylesheet policy.

**VERIFIED:** no `adoptedStyleSheets` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.adoptedStyleSheets = [...]` assignment in inline script is not covered by a constructable-stylesheet prohibition. The static layout checks can still fail if the required CSS strings are removed from the file. No claim covers `CSS.registerProperty` or indirect paths.

## Boundary and threat considerations

The relevant surface is `new CSSStyleSheet()`, `replaceSync`, and assigning `adoptedStyleSheets` on the document or a shadow root. A script can set `display: none` on the boundary text or the disabled Run explanation without using `innerHTML`. The preview's safety argument depends on that text staying visible. A browser stylesheet API is not permission to restyle those statements away.

Constructable stylesheets stay outside Slice 1. A future proposal must separately name which sheets may be adopted and how the required layout strings remain in force. Do not treat the static CSS checks or the `innerHTML` ban as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M284-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `adoptedStyleSheets`.
- Add an inert fixture that constructs a sheet and adopts it, without removing the required static CSS.
- Keep a positive control that the existing static style block remains allowed.
- State that lexical checks do not cover `CSS.registerProperty` unless that unit is added, and do not cover indirect paths.

M284-01 does not authorize checker or test edits, constructable stylesheets, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `adoptedStyleSheets` absence. `registerProperty` was also absent and is not this unit.
- **INFERRED:** no adopted-stylesheet-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, stylesheet, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M284-01 remains owner-gated.

**Unit 284 result:** a distinct `adoptedStyleSheets` boundary is documented. Do not implement M284-01 without owner approval.
