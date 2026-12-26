# Unit 663 — setResourceTimingBufferSize boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `performance.setResourceTimingBufferSize`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a resource-timing buffer change.

`performance.setResourceTimingBufferSize(maxSize)` sets how many resource timing entries are kept. U653 covered `clearResourceTimings`, which empties the buffer. This method changes the size. The preview does not set it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`setResourceTimingBufferSize` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `setResourceTimingBufferSize` pattern.
2. The test module has no setResourceTimingBufferSize fixture. Not a test run.
3. The preview does not call `performance.setResourceTimingBufferSize`.
4. `SECURITY.md` does not define a resource-timing-buffer policy.

**VERIFIED:** no `setResourceTimingBufferSize` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `setResourceTimingBufferSize` call is not covered by U653. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `setResourceTimingBufferSize`. Setting the size to zero drops later resource timings, so a fetch can leave no timing record. This preview does not change the buffer. A buffer-size change is not permission to hide fetches.

`performance.setResourceTimingBufferSize` stays outside Slice 1. A future proposal must keep it separate from `clearResourceTimings`. Do not treat U653 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M663-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `setResourceTimingBufferSize`.
- Add an inert fixture that calls `performance.setResourceTimingBufferSize` and does not call `clearResourceTimings`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M663-01 does not authorize checker or test edits, timing changes, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `setResourceTimingBufferSize` absence.
- **INFERRED:** no setResourceTimingBufferSize-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, timing, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M663-01 remains owner-gated.

**Unit 663 result:** a distinct `performance.setResourceTimingBufferSize` boundary is documented. Do not implement M663-01 without owner approval.
