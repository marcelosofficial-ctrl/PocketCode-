# Unit 668 — cancelVideoFrameCallback boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `cancelVideoFrameCallback`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize cancelling a video-frame callback.

`video.cancelVideoFrameCallback(id)` drops a callback that `requestVideoFrameCallback` scheduled. A requestVideoFrameCallback file already exists and is not this method. U584 covered `cancelAnimationFrame`. The preview does not cancel a video-frame callback.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`cancelVideoFrameCallback` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `cancelVideoFrameCallback` pattern.
2. The test module has no cancelVideoFrameCallback fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `cancelVideoFrameCallback` call.
4. `SECURITY.md` does not define a video-frame-cancel policy.

**VERIFIED:** no `cancelVideoFrameCallback` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `cancelVideoFrameCallback` call is not covered by the existing request-callback file or by U584. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `cancelVideoFrameCallback`. A later script can drop a frame callback that was about to stop a capture or restore a boundary. This preview does not play video. Cancelling a video-frame callback is not permission to stop one.

`cancelVideoFrameCallback` stays outside Slice 1. A future proposal must keep it separate from `requestVideoFrameCallback` and from `cancelAnimationFrame`. Do not treat U584 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M668-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `cancelVideoFrameCallback`.
- Add an inert fixture that calls `cancelVideoFrameCallback` and does not call `requestVideoFrameCallback` or `cancelAnimationFrame`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M668-01 does not authorize checker or test edits, video callbacks, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `cancelVideoFrameCallback` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no cancelVideoFrameCallback-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, video, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M668-01 remains owner-gated.

**Unit 668 result:** a distinct `cancelVideoFrameCallback` boundary is documented. Do not implement M668-01 without owner approval.
