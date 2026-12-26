# Unit 392 — captureStream boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `captureStream`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize capturing a canvas or a media element as a stream.

`HTMLCanvasElement.captureStream` and `HTMLMediaElement.captureStream` produce a `MediaStream` of frames or audio from an element already in the page. That is distinct from U310 `navigator.mediaDevices`, which asks for a camera or microphone, and from U283 OffscreenCanvas. The preview has no canvas and no media element.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`captureStream` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `captureStream` pattern.
2. The test module has no capture-stream fixture. Not a test run.
3. The preview does not call `captureStream` and has no `<canvas>`, `<video>`, or `<audio>`.
4. `SECURITY.md` does not define a canvas-capture or media-element-capture policy.

**VERIFIED:** no `captureStream` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `canvas.captureStream()` call in inline script is not covered by the media-devices audit. A visible `<canvas>` was not this unit. No claim covers `MediaRecorder`, which was not scanned, or indirect paths.

## Boundary and threat considerations

The relevant surface is `captureStream()` and the resulting stream tracks. Frames from a canvas can contain draft text that was drawn there. A stream can then be recorded or sent onward. The current preview never draws the draft. A browser capture method is not permission to export the page as video or to read pixels back out of a canvas.

`captureStream` stays outside Slice 1. A future proposal must separately name the element, the frame rate, and whether any frame may leave the page. Do not treat U310 or U283 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M392-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `captureStream`.
- Add an inert fixture that calls it on a canvas and does not call `mediaDevices` or `getUserMedia`.
- Keep a positive control that the current preview, which has no canvas, remains allowed.
- State that lexical checks do not cover `MediaRecorder` unless that unit is added, and do not cover indirect paths.

M392-01 does not authorize checker or test edits, canvas capture, recording, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `captureStream` absence; no canvas or media element in the preview.
- **INFERRED:** no captureStream-specific direct guard. `MediaRecorder` was not scanned.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, capture, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M392-01 remains owner-gated.

**Unit 392 result:** a distinct `captureStream` boundary is documented. Do not implement M392-01 without owner approval.
