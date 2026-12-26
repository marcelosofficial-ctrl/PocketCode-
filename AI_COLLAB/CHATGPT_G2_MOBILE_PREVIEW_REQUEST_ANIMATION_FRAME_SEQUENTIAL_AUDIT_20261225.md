# Unit 574 — requestAnimationFrame boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `requestAnimationFrame`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize requestAnimationFrame.

`requestAnimationFrame(callback)` schedules a callback before the next repaint. It is part of the Window API. Distinct from ordinary setTimeout. The checker's bans do not name this method. The preview does not call requestAnimationFrame. An older file with a similar name may exist; this is the sequential unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`requestAnimationFrame` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `requestAnimationFrame` pattern.
2. The test module has no requestAnimationFrame fixture. Not a test run.
3. The preview does not call requestAnimationFrame. Updates are synchronous.
4. `SECURITY.md` does not define a requestAnimationFrame policy.

**VERIFIED:** no requestAnimationFrame guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `requestAnimationFrame(...)` call in inline script is not covered by existing bans. No claim covers setTimeout.

## Boundary and threat considerations

The relevant surface is scheduling a callback before the next paint. The preview is a static intake page with no need for animation-frame scheduling. A scripted requestAnimationFrame is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. requestAnimationFrame can drive continuous updates the intake design does not require.

requestAnimationFrame stays outside Slice 1. A future proposal must separately name why animation-frame scheduling would be required. Do not treat setTimeout as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M574-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `requestAnimationFrame`.
- Add an inert fixture that calls `requestAnimationFrame` and does not use setTimeout.
- Keep a positive control that ordinary synchronous updates remain allowed.
- State that lexical checks do not cover setTimeout unless that unit is added.

M574-01 does not authorize checker or test edits, requestAnimationFrame, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `requestAnimationFrame` absence.
- **INFERRED:** no requestAnimationFrame-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M574-01 remains owner-gated.

**Unit 574 result:** a distinct `requestAnimationFrame` boundary is documented. Do not implement M574-01 without owner approval.
