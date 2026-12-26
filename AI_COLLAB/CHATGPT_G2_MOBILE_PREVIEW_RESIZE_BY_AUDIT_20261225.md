# Unit 553 — resizeBy boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `resizeBy`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize resizeBy.

`window.resizeBy(xDelta, yDelta)` resizes the window relative to its current size. It is part of the Window API. Distinct from ordinary CSS. The checker's bans do not name this method. The preview does not call resizeBy.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`resizeBy` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `resizeBy` pattern.
2. The test module has no resizeBy fixture. Not a test run.
3. The preview does not call resizeBy. Layout is static.
4. `SECURITY.md` does not define a resizeBy policy.

**VERIFIED:** no resizeBy guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.resizeBy(...)` call in inline script is not covered by existing bans. No claim covers resizeTo.

## Boundary and threat considerations

The relevant surface is relative window resizing. The preview is a static intake page with no need for scripted window resizing. A scripted resizeBy is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. resizeBy can change the window the intake design does not require.

resizeBy stays outside Slice 1. A future proposal must separately name why relative window resizing would be required. Do not treat ordinary CSS as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M553-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `resizeBy`.
- Add an inert fixture that calls `resizeBy` and does not use CSS.
- Keep a positive control that ordinary layout remains allowed.
- State that lexical checks do not cover resizeTo unless that unit is added.

M553-01 does not authorize checker or test edits, resizeBy, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `resizeBy` absence.
- **INFERRED:** no resizeBy-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M553-01 remains owner-gated.

**Unit 553 result:** a distinct `resizeBy` boundary is documented. Do not implement M553-01 without owner approval.
