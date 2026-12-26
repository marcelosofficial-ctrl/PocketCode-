# Unit 545 — scrollTo boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `scrollTo`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a programmatic scroll.

`window.scrollTo` and `element.scrollTo` move the scroll position. U468 covered `scrollIntoView`, which scrolls one element into view. `scrollBy` was absent in an earlier scan of these pins and is not this method. The preview does not scroll itself.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`scrollTo` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `scrollTo` pattern.
2. The test module has no scrollTo fixture. Not a test run.
3. The preview does not call `scrollTo`.
4. `SECURITY.md` does not define a scrollTo policy.

**VERIFIED:** no `scrollTo` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `scrollTo` call is not covered by U468. No claim covers `scrollBy` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `scrollTo`. Script can move the boundary text or the textarea off the screen, or jump the user to another part of the page. This preview stays where the user put it. A scroll call is not permission to move the page.

`scrollTo` stays outside Slice 1. A future proposal must separately name `scrollBy`. Do not treat U468 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M545-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `scrollTo`.
- Add an inert fixture that calls `scrollTo` and does not call `scrollIntoView`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `scrollBy` unless that name is added, and do not cover indirect paths.

M545-01 does not authorize checker or test edits, programmatic scrolling, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `scrollTo` absence.
- **INFERRED:** no scrollTo-specific direct guard. `scrollBy` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, scroll, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M545-01 remains owner-gated.

**Unit 545 result:** a distinct `scrollTo` boundary is documented. Do not implement M545-01 without owner approval.
