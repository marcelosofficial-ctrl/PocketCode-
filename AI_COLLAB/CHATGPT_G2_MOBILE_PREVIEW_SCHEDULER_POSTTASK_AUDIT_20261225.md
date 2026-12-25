# Unit 270 — scheduler.postTask boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Prioritized Task Scheduling API. `postTask` and `scheduler.` are absent from the checker, tests, preview, and `SECURITY.md`. `setTimeout` and `requestIdleCallback` are also absent from those four files. This audit does not authorize a prioritized task scheduler.

`scheduler.postTask` queues a callback with a priority and a delay or abort signal. It is a scheduling surface, not a network or storage API. It matters here because a future task could run draft processing without going through a named execution button. The preview's Run control stays disabled.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `postTask` and `scheduler.` were re-scanned on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `postTask` or `scheduler` pattern. The checker does reject inline script that mentions `runButton`, and the Run control is required to stay disabled. That is an execution-control rule, not a scheduler ban.
2. The test module has no inspected `postTask` identifier and no fixture for priority, delay, or abort. Not a test run.
3. The preview does not call `scheduler.postTask`, `setTimeout`, or `requestIdleCallback`.
4. `SECURITY.md` does not define a task-priority or background-callback policy.

**VERIFIED:** no scheduler-specific guard, fixture, preview use, or SECURITY policy was found. `setTimeout` and `requestIdleCallback` are also absent from the four files; that absence is an inventory fact, not a dedicated ban.

**INFERRED:** a future direct `scheduler.postTask` call in inline script is not covered by a scheduler-specific prohibition. If the callback also enabled Run, the existing `runButton` rule could still reject it. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `scheduler.postTask(callback, options)` with `priority` (`user-blocking`, `user-visible`, `background`), `delay`, and `signal`. A background task can keep working after the gesture that queued it. For this preview, the risk is not CPU heat. It is an extra way to run logic against the draft while the visible Run control stays disabled. A browser scheduler is not permission to execute the draft.

Prioritized scheduling stays outside Slice 1. A future proposal must separately name the priority, what the callback may read, and why it would not be ordinary inline UI code. Do not treat the disabled Run button as a scheduler ban.

Upstream specification and browser support were **NOT RESEARCHED**.

## M270-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `postTask`.
- Add an inert fixture for `scheduler.postTask` with a background priority.
- Keep a positive control that the current click handlers for Clear and sample copy remain allowed.
- State that lexical checks do not cover `setTimeout` unless that identifier is added in its own unit, and do not cover indirect paths.

M270-01 does not authorize checker or test edits, background tasks, draft execution, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `postTask` and `scheduler.` absence. `setTimeout` and `requestIdleCallback` are also absent and are not claimed as bans.
- **INFERRED:** no postTask-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, scheduler, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M270-01 remains owner-gated.

**Unit 270 result:** a distinct `scheduler.postTask` boundary is documented. Do not implement M270-01 without owner approval.
