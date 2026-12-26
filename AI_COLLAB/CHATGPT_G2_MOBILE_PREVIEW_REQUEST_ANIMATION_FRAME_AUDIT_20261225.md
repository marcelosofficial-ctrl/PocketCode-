# Unit 384 — requestAnimationFrame boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `requestAnimationFrame` or `cancelAnimationFrame`. Both names are absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a per-frame loop.

`requestAnimationFrame` schedules a function before the next paint, usually about once per frame. It is not U278 `requestIdleCallback`, which waits for idle time, and it is not a timer. The preview does not animate.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Both animation-frame names were re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `requestAnimationFrame` or `cancelAnimationFrame` pattern. It does reject script that mentions `runButton`.
2. The test module has no animation-frame fixture. Not a test run.
3. The preview updates the file list and the counter inside event handlers. It does not schedule a frame.
4. `SECURITY.md` does not define an animation-frame policy.

**VERIFIED:** no animation-frame guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future direct `requestAnimationFrame` call in inline script is not covered by the idle-callback audit. A callback that also mentioned `runButton` could still trip that rule. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `requestAnimationFrame(callback)` and the timestamp it receives. A loop that reschedules itself can read the draft on every frame while the page is visible. That is continuous work, not a paint the current preview needs. A browser frame slot is not permission to execute the draft or to sample it continuously.

Animation frames stay outside Slice 1. A future proposal must separately name what the callback may read and why a frame loop is required. Do not treat U278 as this ban.

Upstream specification and browser support were **NOT RESEARCHED**.

## M384-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `requestAnimationFrame`.
- Add an inert fixture that schedules one frame and does not mention `runButton` or `requestIdleCallback`.
- Keep a positive control that the existing event handlers remain allowed.
- State that lexical checks do not cover indirect paths.

M384-01 does not authorize checker or test edits, frame loops, draft execution, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `requestAnimationFrame` and `cancelAnimationFrame` absence.
- **INFERRED:** no animation-frame-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, frame, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M384-01 remains owner-gated.

**Unit 384 result:** a distinct `requestAnimationFrame` boundary is documented. Do not implement M384-01 without owner approval.
