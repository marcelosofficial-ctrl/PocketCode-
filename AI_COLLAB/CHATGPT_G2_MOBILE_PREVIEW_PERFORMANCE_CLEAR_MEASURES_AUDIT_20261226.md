# Unit 825 — performance.clearMeasures boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `performance.clearMeasures`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize performance.clearMeasures access.

`performance.clearMeasures` removes performance measures. It is distinct from U824 `performance.clearMarks` and U823 `performance.measure`. The preview does not call performance.clearMeasures.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`performance.clearMeasures` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `clearMeasures` pattern.
2. The test module has no performance.clearMeasures fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `clearMeasures` use.
4. `SECURITY.md` does not define a performance.clearMeasures policy.

**VERIFIED:** no `performance.clearMeasures` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `performance.clearMeasures` call is not covered by U823, U824, or by existing bans. No claim covers `navigator.userActivation` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `performance.clearMeasures`. Script can remove performance measures, which can contribute to timeline observations. This preview does not call performance.clearMeasures. Calling performance.clearMeasures is not permission to manage the performance timeline.

`performance.clearMeasures` stays outside Slice 1. A future proposal must separately name `navigator.userActivation`. Do not treat U823, U824, or ordinary performance access as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M825-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `clearMeasures`.
- Add an inert fixture that calls `performance.clearMeasures` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `measure` or `clearMarks` unless those names are added, and do not cover indirect paths.

M825-01 does not authorize checker or test edits, performance.clearMeasures access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `clearMeasures` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no performance.clearMeasures-specific direct guard. `navigator.userActivation` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, performance.clearMeasures, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M825-01 remains owner-gated.

**Unit 825 result:** a distinct `performance.clearMeasures` boundary is documented. Do not implement M825-01 without owner approval.
