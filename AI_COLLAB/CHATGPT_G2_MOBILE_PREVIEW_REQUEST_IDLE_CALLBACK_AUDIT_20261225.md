# Unit 278 — requestIdleCallback boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `requestIdleCallback` or `cancelIdleCallback`. Both names are absent from the checker, tests, preview, and `SECURITY.md`. U270 recorded that absence while auditing `scheduler.postTask` and explicitly did not treat it as a ban. This unit is the dedicated idle-callback boundary. It does not authorize idle work.

`requestIdleCallback` runs a function when the browser considers the main thread idle. It is a different scheduler from `scheduler.postTask`. The preview's Run control stays disabled. An idle callback would be another way to run logic without using that control.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `requestIdleCallback` and `cancelIdleCallback` were re-scanned on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `requestIdleCallback` or `cancelIdleCallback` pattern. The checker does reject inline script that mentions `runButton`. That is an execution-control rule, not an idle-callback ban.
2. The test module has no idle-callback fixture. Not a test run.
3. The preview does not call `requestIdleCallback`. U270 also found `setTimeout` absent. Absence is not a `setTimeout` ban; `setTimeout` remains its own unscanned-as-a-unit name.
4. `SECURITY.md` does not define an idle-callback policy.

**VERIFIED:** no idle-callback guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future direct `requestIdleCallback` call in inline script is not covered by an idle-specific prohibition. If the callback also mentioned `runButton`, the existing rule could still reject it. No claim covers `setTimeout` or indirect paths.

## Boundary and threat considerations

The relevant surface is `requestIdleCallback(callback, {timeout})`, the `IdleDeadline`, and `cancelIdleCallback`. The callback can read the draft after the user has stopped typing. For this preview, the risk is not battery. It is deferred logic that the disabled Run button does not reveal. A browser idle slot is not permission to execute the draft.

Idle callbacks stay outside Slice 1. A future proposal must separately name what the callback may read and why it is not ordinary inline UI code. Do not treat U270 as this ban.

Upstream specification and browser support were **NOT RESEARCHED**.

## M278-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `requestIdleCallback`.
- Add an inert fixture that schedules an idle callback and does not mention `runButton`, so the rejection does not depend on the Run rule.
- Keep a positive control that the existing click handlers remain allowed.
- State that lexical checks do not cover `setTimeout` unless that unit is added, and do not cover indirect paths.

M278-01 does not authorize checker or test edits, idle work, draft execution, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `requestIdleCallback` and `cancelIdleCallback` absence.
- **INFERRED:** no idle-callback-specific direct guard. `setTimeout` is absent and still not a documented ban.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, idle callback, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M278-01 remains owner-gated.

**Unit 278 result:** a distinct `requestIdleCallback` boundary is documented. Do not implement M278-01 without owner approval.
