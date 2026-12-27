# Unit 822 — performance.mark boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `performance.mark`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize performance.mark access.

`performance.mark` creates a named timestamp in the performance timeline. It is distinct from U821 `performance.getEntries` and U808 `performance.now`. The preview does not call performance.mark.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`performance.mark` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `mark` pattern for the performance method.
2. The test module has no performance.mark fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `mark` use.
4. `SECURITY.md` does not define a performance.mark policy.

**VERIFIED:** no `performance.mark` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `performance.mark` call is not covered by U821, U808, or by existing bans. No claim covers other performance methods as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `performance.mark`. Script can create performance marks, which can contribute to timing observations. This preview does not call performance.mark. Calling performance.mark is not permission to measure timing or adapt behavior.

`performance.mark` stays outside Slice 1. A future proposal must separately name related performance methods. Do not treat U821, U808, or ordinary performance access as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M822-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `mark`.
- Add an inert fixture that calls `performance.mark` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `getEntries` or `now` unless those names are added, and do not cover indirect paths.

M822-01 does not authorize checker or test edits, performance.mark access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `mark` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no performance.mark-specific direct guard. Related performance methods were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, performance.mark, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M822-01 remains owner-gated.

**Unit 822 result:** a distinct `performance.mark` boundary is documented. Do not implement M822-01 without owner approval.
