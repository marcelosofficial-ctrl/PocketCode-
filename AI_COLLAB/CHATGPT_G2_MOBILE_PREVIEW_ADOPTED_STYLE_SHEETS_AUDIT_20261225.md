# Unit 658 — adoptedStyleSheets boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `adoptedStyleSheets`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize constructable stylesheets.

`document.adoptedStyleSheets` applies `CSSStyleSheet` objects that were built in script. A `<style>` element was not this property. The preview does not assign `adoptedStyleSheets`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`adoptedStyleSheets` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `adoptedStyleSheets` pattern.
2. The test module has no adoptedStyleSheets fixture. Not a test run.
3. The preview does not assign `document.adoptedStyleSheets`.
4. `SECURITY.md` does not define a constructable-stylesheet policy.

**VERIFIED:** no `adoptedStyleSheets` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `adoptedStyleSheets` assignment is not covered by a `<style>` check that does not exist in these bytes. No claim covers `CSSStyleSheet.replace` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `adoptedStyleSheets`. Script can restyle the preview, hide the boundary text, or overlay the draft, without adding a style element. This preview does not adopt stylesheets. Constructable stylesheets are not permission to inject CSS.

`adoptedStyleSheets` stays outside Slice 1. A future proposal must separately name `CSSStyleSheet.replace`. Do not treat a static stylesheet link as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M658-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `adoptedStyleSheets`.
- Add an inert fixture that assigns `document.adoptedStyleSheets` and does not call `CSSStyleSheet.replace`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `CSSStyleSheet.replace` unless that name is added, and do not cover indirect paths.

M658-01 does not authorize checker or test edits, stylesheets, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `adoptedStyleSheets` absence.
- **INFERRED:** no adoptedStyleSheets-specific direct guard. `CSSStyleSheet.replace` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, CSS, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M658-01 remains owner-gated.

**Unit 658 result:** a distinct `adoptedStyleSheets` boundary is documented. Do not implement M658-01 without owner approval.
