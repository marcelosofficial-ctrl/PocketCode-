# Unit 526 — performance.mark boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `performance.mark`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize performance marks.

`performance.mark(name)` creates a named timestamp in the performance timeline. It is part of the User Timing API. Distinct from U521 `performance.now`. The checker's bans do not name this method. The preview does not create performance marks.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`performance.mark` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `performance.mark` pattern.
2. The test module has no performance.mark fixture. Not a test run.
3. The preview does not create performance marks. Updates are ordinary textContent.
4. `SECURITY.md` does not define a performance.mark policy.

**VERIFIED:** no performance.mark guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `performance.mark(...)` call in inline script is not covered by existing bans or by U521. No claim covers performance.measure.

## Boundary and threat considerations

The relevant surface is creating named timestamps in the performance timeline. The preview is a static intake page with no need for user-timing marks. A scripted mark is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. performance.mark can populate the timeline the intake design does not require.

performance.mark stays outside Slice 1. A future proposal must separately name why performance marks would be required. Do not treat U521 as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M526-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `performance.mark`.
- Add an inert fixture that calls `performance.mark` and does not call `performance.now`.
- Keep a positive control that ordinary textContent updates remain allowed.
- State that lexical checks do not cover performance.measure unless that unit is added.

M526-01 does not authorize checker or test edits, performance marks, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `performance.mark` absence.
- **INFERRED:** no performance.mark-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M526-01 remains owner-gated.

**Unit 526 result:** a distinct `performance.mark` boundary is documented. Do not implement M526-01 without owner approval.
