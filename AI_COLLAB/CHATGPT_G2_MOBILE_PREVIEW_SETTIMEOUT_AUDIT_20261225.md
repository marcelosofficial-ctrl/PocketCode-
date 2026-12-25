# Unit 286 — setTimeout boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not schedule delayed callbacks. `setTimeout` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize delayed script execution.

`setTimeout` (and `setInterval`) lets script run a function after a delay or repeatedly. That can change the DOM or styles after the static checks have passed. It is distinct from the existing event listeners in the preview.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview script |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `setTimeout` was re-scanned on 2026-12-25 and remains absent. Prior unit U278 noted that the requestIdleCallback ban does not cover `setTimeout`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `setTimeout` or `setInterval` pattern. The checker bans certain dynamic-code and network APIs. Those checks read the file text. They do not watch timers scheduled later.
2. The test module has no setTimeout fixture. Not a test run.
3. The preview script uses only synchronous event handlers and direct DOM updates. It does not call `setTimeout`.
4. `SECURITY.md` does not define a timer policy.

**VERIFIED:** no `setTimeout` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `setTimeout(...)` call in inline script is not covered by a timer prohibition. The static checks can still fail if forbidden patterns appear in the source text. No claim covers `requestIdleCallback` or indirect paths.

## Boundary and threat considerations

The relevant surface is `setTimeout(fn, delay)` or `setInterval`. A script can schedule a callback that later sets `textContent` on boundary elements, hides controls, or alters the disabled state of Run after the page has loaded. The preview's safety argument depends on the disabled Run and the boundary text remaining as written.

Timers stay outside Slice 1. A future proposal must separately name which delays are allowed and how the required controls remain in force. Do not treat the existing event-listener code as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M286-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `setTimeout` or `setInterval`.
- Add an inert fixture that calls `setTimeout` without enabling Run or removing required text.
- Keep a positive control that the existing event listeners remain allowed.
- State that lexical checks do not cover `requestIdleCallback` unless that unit is already recorded, and do not cover indirect paths.

M286-01 does not authorize checker or test edits, timers, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `setTimeout` absence.
- **INFERRED:** no timer-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, timer, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M286-01 remains owner-gated.

**Unit 286 result:** a distinct `setTimeout` boundary is documented. Do not implement M286-01 without owner approval.
