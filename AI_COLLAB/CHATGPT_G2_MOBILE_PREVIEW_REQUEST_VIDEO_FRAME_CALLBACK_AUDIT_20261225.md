# Unit 397 — requestVideoFrameCallback boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `requestVideoFrameCallback`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a video-frame callback.

`HTMLVideoElement.requestVideoFrameCallback` runs a function when a video frame is presented. That is distinct from U384 `requestAnimationFrame`, which is tied to the page's paint, not to a video element. The preview has no video element.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`requestVideoFrameCallback` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `requestVideoFrameCallback` pattern.
2. The test module has no video-frame-callback fixture. Not a test run.
3. The preview has no `<video>` element and does not call this method.
4. `SECURITY.md` does not define a video-frame callback policy.

**VERIFIED:** no video-frame-callback guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `video.requestVideoFrameCallback` call in inline script is not covered by the U384 animation-frame audit. No claim covers a `<video>` element by itself, or indirect paths.

## Boundary and threat considerations

The relevant surface is `requestVideoFrameCallback(callback)` and the metadata it receives, including presentation time and media time. A callback can run for every presented frame while a video plays. This preview does not play video. A frame callback is not permission to decode media or to keep a loop running beside the disabled Run control.

Video-frame callbacks stay outside Slice 1. A future proposal must separately name the video source and what the callback may read. Do not treat U384 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M397-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `requestVideoFrameCallback`.
- Add an inert fixture that calls it and does not call `requestAnimationFrame`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover a `<video>` tag unless that pattern is added, and do not cover indirect paths.

M397-01 does not authorize checker or test edits, video, frame callbacks, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `requestVideoFrameCallback` absence; no video element in the preview.
- **INFERRED:** no video-frame-callback-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, video, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M397-01 remains owner-gated.

**Unit 397 result:** a distinct `requestVideoFrameCallback` boundary is documented. Do not implement M397-01 without owner approval.
