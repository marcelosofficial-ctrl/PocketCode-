# Unit 552 — scrollBy boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `scrollBy`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize scrollBy.

`window.scrollBy(x, y)` or `element.scrollBy` scrolls relative to the current position. It is part of the CSSOM View API. Distinct from U545 `scrollTo`. The checker's bans do not name this method. The preview does not call scrollBy.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`scrollBy` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `scrollBy` pattern.
2. The test module has no scrollBy fixture. Not a test run.
3. The preview does not call scrollBy. Scrolling is ordinary browser behavior.
4. `SECURITY.md` does not define a scrollBy policy.

**VERIFIED:** no scrollBy guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `scrollBy(...)` call in inline script is not covered by existing bans or by U545. No claim covers scrollTo.

## Boundary and threat considerations

The relevant surface is relative scrolling. The preview is a static intake page with no need for scripted relative scrolls. A scripted scrollBy is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. scrollBy can move the viewport the intake design does not require.

scrollBy stays outside Slice 1. A future proposal must separately name why relative scrolling would be required. Do not treat U545 as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M552-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `scrollBy`.
- Add an inert fixture that calls `scrollBy` and does not call `scrollTo`.
- Keep a positive control that ordinary layout remains allowed.
- State that lexical checks do not cover scrollTo unless that unit is considered.

M552-01 does not authorize checker or test edits, scrollBy, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `scrollBy` absence.
- **INFERRED:** no scrollBy-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M552-01 remains owner-gated.

**Unit 552 result:** a distinct `scrollBy` boundary is documented. Do not implement M552-01 without owner approval.
