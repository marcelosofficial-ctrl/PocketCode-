# Unit 403 — matchMedia boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `matchMedia`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a scripted media query.

`matchMedia` evaluates a media query and can listen for changes. The preview already has a static `@media (max-width: 560px)` rule. That CSS is not this API. U404 covers `visualViewport` separately. A media query in a stylesheet does not call `matchMedia`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | static CSS checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview, including its media query |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`matchMedia` was re-scanned across those bytes on 2026-12-25. The preview CSS does contain a `560px` media query. That fact is a stylesheet rule, not a `matchMedia` call.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `matchMedia` pattern. The checker requires the static 560px breakpoint in the file text.
2. The test module has no `matchMedia` fixture. Not a test run.
3. The preview does not call `window.matchMedia` and does not add a change listener.
4. `SECURITY.md` does not define a scripted media-query policy.

**VERIFIED:** no `matchMedia` guard, fixture, preview call, or SECURITY policy was found. The static 560px rule exists and is a different mechanism.

**INFERRED:** a future `matchMedia("(max-width: 560px)")` call is not covered by the static CSS check. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `matchMedia(query)`, `matches`, and `addEventListener("change")`. Script can learn the viewport, `prefers-color-scheme`, `prefers-reduced-motion`, `hover`, `pointer`, and `display-mode`, and it can react when they change. Those answers describe the device. The static CSS breakpoint only changes layout. A scripted query is not permission to fingerprint the device or to hide boundary text when a query matches.

`matchMedia` stays outside Slice 1. A future proposal must separately name the query and what may change when it matches. Do not treat the existing `@media` block or U404 as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M403-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `matchMedia`.
- Add an inert fixture that calls `matchMedia` and leaves the static `@media (max-width: 560px)` block in place.
- Keep a positive control that the existing stylesheet remains allowed.
- State that lexical checks do not cover every `@media` rule, which is currently required, and do not cover indirect paths.

M403-01 does not authorize checker or test edits, scripted media queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `matchMedia` absence; static 560px media query present in the preview.
- **INFERRED:** no matchMedia-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, media query, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M403-01 remains owner-gated.

**Unit 403 result:** a distinct `matchMedia` boundary is documented. Do not implement M403-01 without owner approval.
