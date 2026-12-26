# Unit 468 — scrollIntoView boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `scrollIntoView`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize programmatic scrolling.

`element.scrollIntoView()` scrolls the element into the visible area of the browser window. It is part of the Element API. Distinct from ordinary layout. The checker's bans do not name this method. The preview does not scroll elements into view.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`scrollIntoView` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `scrollIntoView` pattern.
2. The test module has no scrollIntoView fixture. Not a test run.
3. The preview does not scroll elements into view. Layout is static.
4. `SECURITY.md` does not define a scrollIntoView policy.

**VERIFIED:** no scrollIntoView guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `element.scrollIntoView()` call in inline script is not covered by existing bans. No claim covers ordinary scroll events.

## Boundary and threat considerations

The relevant surface is programmatic scrolling. The preview is a static intake page with no need for forced scrolling. A scripted scroll is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. scrollIntoView can move the viewport and focus the intake design does not require.

scrollIntoView stays outside Slice 1. A future proposal must separately name why programmatic scrolling would be required. Do not treat ordinary layout as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M468-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `scrollIntoView`.
- Add an inert fixture that calls `scrollIntoView` and does not use ordinary scroll events.
- Keep a positive control that ordinary layout remains allowed.
- State that lexical checks do not cover ordinary scroll events unless that unit is added.

M468-01 does not authorize checker or test edits, programmatic scrolling, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `scrollIntoView` absence.
- **INFERRED:** no scrollIntoView-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M468-01 remains owner-gated.

**Unit 468 result:** a distinct `scrollIntoView` boundary is documented. Do not implement M468-01 without owner approval.
