# Unit 564 — moveBy boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `moveBy`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a relative window move.

`window.moveBy(dx, dy)` tries to move the window by an offset. U546 covered `moveTo`, which sets an absolute position. U553 covered `resizeBy`. This method is the relative move. Browsers often ignore it on a normal tab. The preview does not move a window.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`moveBy` was re-scanned across those bytes on 2026-12-26. Numbers U558–U563 were left unused because the previous handoff had queued other names.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `moveBy` pattern.
2. The test module has no moveBy fixture. Not a test run.
3. The preview does not call `moveBy`.
4. `SECURITY.md` does not define a relative window-move policy.

**VERIFIED:** no `moveBy` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `window.moveBy` call is not covered by U546 or U553. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `moveBy`. If it is honored, the window can be nudged off the place the user left it, including off a shared screen. This preview does not control the window chrome. A relative move is not permission to nudge the browser.

`moveBy` stays outside Slice 1. A future proposal must keep it separate from `moveTo` and `resizeBy`. Do not treat U546 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M564-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `moveBy`.
- Add an inert fixture that calls `moveBy` and does not call `moveTo` or `resizeBy`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M564-01 does not authorize checker or test edits, window moves, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `moveBy` absence.
- **INFERRED:** no moveBy-specific direct guard.
- **UNKNOWN:** browser enforcement and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, window chrome, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M564-01 remains owner-gated.

**Unit 564 result:** a distinct `moveBy` boundary is documented. Do not implement M564-01 without owner approval.
