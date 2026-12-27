# Unit 841 — requestIdleCallback boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `requestIdleCallback`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize requestIdleCallback access.

`requestIdleCallback` schedules a callback to run when the browser is idle. It is distinct from U840 `document.createComment` and U707 `setTimeout`. The preview does not call requestIdleCallback.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`requestIdleCallback` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `requestIdleCallback` pattern.
2. The test module has no requestIdleCallback fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `requestIdleCallback` use.
4. `SECURITY.md` does not define a requestIdleCallback policy.

**VERIFIED:** no `requestIdleCallback` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `requestIdleCallback` call is not covered by U707 or by existing bans. No claim covers `performance.timing` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `requestIdleCallback`. Script can schedule idle callbacks, which can contribute to deferred execution. This preview does not call requestIdleCallback. Calling requestIdleCallback is not permission to defer execution or schedule work.

`requestIdleCallback` stays outside Slice 1. A future proposal must separately name `performance.timing`. Do not treat U707 or ordinary scheduling as this function.

Upstream specification and browser support were **NOT RESEARCHED**.

## M841-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `requestIdleCallback`.
- Add an inert fixture that calls `requestIdleCallback` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `setTimeout` or `timing` unless those names are added, and do not cover indirect paths.

M841-01 does not authorize checker or test edits, requestIdleCallback access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `requestIdleCallback` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no requestIdleCallback-specific direct guard. `performance.timing` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, requestIdleCallback, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M841-01 remains owner-gated.

**Unit 841 result:** a distinct `requestIdleCallback` boundary is documented. Do not implement M841-01 without owner approval.
