# Unit 809 — performance.timeOrigin boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `performance.timeOrigin`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize performance.timeOrigin access.

`performance.timeOrigin` returns the high-resolution time origin. It is distinct from U808 `performance.now`. The preview does not read the time origin.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`performance.timeOrigin` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `timeOrigin` pattern.
2. The test module has no performance.timeOrigin fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `timeOrigin` use.
4. `SECURITY.md` does not define a performance.timeOrigin policy.

**VERIFIED:** no `performance.timeOrigin` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `performance.timeOrigin` read is not covered by U808 or by existing bans. No claim covers `navigator.doNotTrack` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `performance.timeOrigin`. Script can read the time origin, which can contribute to timing observations. This preview does not read the time origin. Reading the time origin is not permission to measure absolute timing or adapt behavior.

`performance.timeOrigin` stays outside Slice 1. A future proposal must separately name `navigator.doNotTrack`. Do not treat U808 or ordinary performance access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M809-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `timeOrigin`.
- Add an inert fixture that reads `performance.timeOrigin` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `now` unless that name is added, and do not cover indirect paths.

M809-01 does not authorize checker or test edits, performance.timeOrigin access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `timeOrigin` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no performance.timeOrigin-specific direct guard. `navigator.doNotTrack` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, performance.timeOrigin, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M809-01 remains owner-gated.

**Unit 809 result:** a distinct `performance.timeOrigin` boundary is documented. Do not implement M809-01 without owner approval.
