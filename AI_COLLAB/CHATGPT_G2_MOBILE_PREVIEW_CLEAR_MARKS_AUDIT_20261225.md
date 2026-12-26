# Unit 630 — performance.clearMarks boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `performance.clearMarks`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize clearing performance marks.

`performance.clearMarks(name)` deletes named marks. U526 covered `performance.mark`. U532 covered `performance.measure`. This method erases marks. The preview does not clear them.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`performance.clearMarks` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `clearMarks` pattern.
2. The test module has no clearMarks fixture. Not a test run.
3. The preview does not call `performance.clearMarks`.
4. `SECURITY.md` does not define a clear-marks policy.

**VERIFIED:** no `clearMarks` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `performance.clearMarks()` call is not covered by U526 or U532. No claim covers `performance.clearMeasures` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `clearMarks`. Script can erase timing marks another part of the page recorded, including marks that would have shown how long a step took. This preview does not record or erase marks. Clearing marks is not permission to hide timing.

`performance.clearMarks` stays outside Slice 1. A future proposal must separately name `clearMeasures`. Do not treat U526 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M630-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `clearMarks`.
- Add an inert fixture that calls `performance.clearMarks` and does not call `performance.mark` or `performance.clearMeasures`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `clearMeasures` unless that name is added, and do not cover indirect paths.

M630-01 does not authorize checker or test edits, timing erasure, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `clearMarks` absence.
- **INFERRED:** no clearMarks-specific direct guard. `clearMeasures` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, timing, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M630-01 remains owner-gated.

**Unit 630 result:** a distinct `performance.clearMarks` boundary is documented. Do not implement M630-01 without owner approval.
