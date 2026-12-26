# Unit 640 — MediaRecorder boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `MediaRecorder`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize media recording.

`new MediaRecorder(stream)` records a media stream into a blob. `getUserMedia` was not this constructor. U591 covered `navigator.mediaSession`, which is lock-screen metadata. The preview does not record.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`MediaRecorder` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `MediaRecorder` pattern.
2. The test module has no MediaRecorder fixture. Not a test run.
3. The preview does not construct a `MediaRecorder`.
4. `SECURITY.md` does not define a media-recorder policy.

**VERIFIED:** no `MediaRecorder` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new MediaRecorder` call is not covered by U591. No claim covers `getUserMedia` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `MediaRecorder`. A stream from the microphone, the camera, or a canvas can be saved as a blob. That blob can hold the draft if it was drawn, or it can hold audio from the room. This preview does not record. A recorder is not permission to capture a stream.

`MediaRecorder` stays outside Slice 1. A future proposal must separately name `getUserMedia`. Do not treat U591 as this constructor.

Upstream specification and browser support were **NOT RESEARCHED**.

## M640-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `MediaRecorder`.
- Add an inert fixture that constructs a `MediaRecorder` and does not call `getUserMedia` or use `navigator.mediaSession`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `getUserMedia` unless that name is added, and do not cover indirect paths.

M640-01 does not authorize checker or test edits, recording, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `MediaRecorder` absence.
- **INFERRED:** no MediaRecorder-specific direct guard. `getUserMedia` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, recording, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M640-01 remains owner-gated.

**Unit 640 result:** a distinct `MediaRecorder` boundary is documented. Do not implement M640-01 without owner approval.
