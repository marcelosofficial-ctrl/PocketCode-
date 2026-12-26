# Unit 383 — queueMicrotask boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `queueMicrotask`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a microtask.

`queueMicrotask` runs a function after the current script and before the next paint or timer. It is not `setTimeout` (U286), not `setInterval` (U382), and not `requestIdleCallback` (U278). The `eval` and `new Function` bans do not match this name.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`queueMicrotask` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `queueMicrotask` pattern. It does reject script that mentions `runButton`.
2. The test module has no microtask fixture. Not a test run.
3. The preview does not call `queueMicrotask`. Its click handlers run in the event callback itself.
4. `SECURITY.md` does not define a microtask policy.

**VERIFIED:** no microtask guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future direct `queueMicrotask` call in inline script is not covered by the timer audits. A callback that also mentioned `runButton` could still trip that rule. No claim covers a promise `.then`, which is a different spelling, or indirect paths.

## Boundary and threat considerations

The relevant surface is `queueMicrotask(callback)`. The callback runs before the browser paints, so it can change the draft or a status string before the user sees the click finish. That is still deferred logic. A microtask checkpoint is not permission to execute the draft, and it is not a substitute for the disabled Run control.

Microtasks stay outside Slice 1 as a scheduled execution surface. A future proposal must separately name what the callback may read. Do not treat a promise or a timer audit as this name.

Upstream specification and browser support were **NOT RESEARCHED**.

## M383-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `queueMicrotask`.
- Add an inert fixture that queues a microtask and does not mention `runButton` or `setTimeout`.
- Keep a positive control that the existing click handlers remain allowed.
- State that lexical checks do not cover every promise continuation unless that spelling is added, and do not cover indirect paths.

M383-01 does not authorize checker or test edits, microtasks, draft execution, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `queueMicrotask` absence.
- **INFERRED:** no microtask-specific direct guard. Promise `.then` was not this scan.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, microtask, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M383-01 remains owner-gated.

**Unit 383 result:** a distinct `queueMicrotask` boundary is documented. Do not implement M383-01 without owner approval.
