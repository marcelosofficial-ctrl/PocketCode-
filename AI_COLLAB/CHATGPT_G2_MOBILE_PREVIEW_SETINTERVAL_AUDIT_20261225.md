# Unit 382 — setInterval boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `setInterval`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. U286 already covered `setTimeout`. A one-shot timer is not a repeating timer. This audit does not authorize an interval.

`setInterval` runs a function on a delay, then again until it is cleared. The preview's Run control stays disabled. A repeating callback is another way to keep reading the draft without using that control.

## Exact source pins

Git blob SHAs of the four reviewed files, unchanged from the U381 checkpoint:

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`setInterval` was re-scanned across those bytes on 2026-12-25. The checker contains `eval` and `new Function` bans. It does not contain `setInterval` or `setTimeout`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `setInterval` or `clearInterval` pattern. It does reject inline script that mentions `runButton`.
2. The test module has no interval fixture. Not a test run.
3. The preview does not call `setInterval`.
4. `SECURITY.md` does not define a repeating-timer policy.

**VERIFIED:** no interval guard, fixture, preview use, or SECURITY policy was found. U286 is a different unit.

**INFERRED:** a future direct `setInterval` call in inline script is not covered by the `setTimeout` audit or by the `eval` ban. If the callback also mentioned `runButton`, that separate rule could still reject it. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `setInterval(callback, delay)` and `clearInterval`. The callback can read the textarea on every tick after the user has stopped typing. For this preview, the risk is not the clock. It is work the disabled Run button does not show. A browser timer is not permission to execute the draft.

Intervals stay outside Slice 1. A future proposal must separately name the delay, what the callback may read, and why it is not a one-shot UI update. Do not treat U286 or U278 as this ban.

Upstream specification and browser support were **NOT RESEARCHED**.

## M382-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `setInterval` that does not depend on the `setTimeout` pattern.
- Add an inert fixture that starts an interval and does not mention `runButton`.
- Keep a positive control that the existing click handlers remain allowed.
- State that lexical checks do not cover indirect paths.

M382-01 does not authorize checker or test edits, intervals, draft execution, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `setInterval` absence.
- **INFERRED:** no interval-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, timer, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M382-01 remains owner-gated.

**Unit 382 result:** a distinct `setInterval` boundary is documented. Do not implement M382-01 without owner approval.
