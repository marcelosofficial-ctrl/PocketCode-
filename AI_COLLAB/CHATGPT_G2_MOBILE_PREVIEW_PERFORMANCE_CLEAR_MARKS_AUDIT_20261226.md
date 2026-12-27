# Unit 824 — performance.clearMarks boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `performance.clearMarks`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize performance.clearMarks access.

`performance.clearMarks` removes performance marks. It is distinct from U823 `performance.measure` and U822 `performance.mark`. The preview does not call performance.clearMarks.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`performance.clearMarks` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `clearMarks` pattern.
2. The test module has no performance.clearMarks fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `clearMarks` use.
4. `SECURITY.md` does not define a performance.clearMarks policy.

**VERIFIED:** no `performance.clearMarks` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `performance.clearMarks` call is not covered by U822, U823, or by existing bans. No claim covers `performance.clearMeasures` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `performance.clearMarks`. Script can remove performance marks, which can contribute to timeline observations. This preview does not call performance.clearMarks. Calling performance.clearMarks is not permission to manage the performance timeline.

`performance.clearMarks` stays outside Slice 1. A future proposal must separately name `performance.clearMeasures`. Do not treat U822, U823, or ordinary performance access as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M824-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `clearMarks`.
- Add an inert fixture that calls `performance.clearMarks` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `mark` or `clearMeasures` unless those names are added, and do not cover indirect paths.

M824-01 does not authorize checker or test edits, performance.clearMarks access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `clearMarks` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no performance.clearMarks-specific direct guard. `performance.clearMeasures` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, performance.clearMarks, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M824-01 remains owner-gated.

**Unit 824 result:** a distinct `performance.clearMarks` boundary is documented. Do not implement M824-01 without owner approval.
