# Unit 823 — performance.measure boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `performance.measure`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize performance.measure access.

`performance.measure` creates a named duration measurement between marks. It is distinct from U822 `performance.mark`. The preview does not call performance.measure.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`performance.measure` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `measure` pattern for the performance method.
2. The test module has no performance.measure fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `measure` use.
4. `SECURITY.md` does not define a performance.measure policy.

**VERIFIED:** no `performance.measure` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `performance.measure` call is not covered by U822 or by existing bans. No claim covers `performance.clearMarks` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `performance.measure`. Script can create performance measures, which can contribute to timing observations. This preview does not call performance.measure. Calling performance.measure is not permission to measure durations or adapt behavior.

`performance.measure` stays outside Slice 1. A future proposal must separately name `performance.clearMarks`. Do not treat U822 or ordinary performance access as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M823-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `measure`.
- Add an inert fixture that calls `performance.measure` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `mark` or `clearMarks` unless those names are added, and do not cover indirect paths.

M823-01 does not authorize checker or test edits, performance.measure access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `measure` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no performance.measure-specific direct guard. `performance.clearMarks` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, performance.measure, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M823-01 remains owner-gated.

**Unit 823 result:** a distinct `performance.measure` boundary is documented. Do not implement M823-01 without owner approval.
