# Unit 475 — getDisplayMedia boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `getDisplayMedia`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize screen capture.

`navigator.mediaDevices.getDisplayMedia()` asks the user to share a screen, a window, or a tab. The resulting video can include the draft that is on the page. U474 covers `getUserMedia`, which is the camera and microphone. This method is the display.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`getDisplayMedia` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getDisplayMedia` pattern.
2. The test module has no getDisplayMedia fixture. Not a test run.
3. The preview does not request a display stream.
4. `SECURITY.md` does not define a screen-capture policy.

**VERIFIED:** no `getDisplayMedia` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `getDisplayMedia()` call is not covered by U474 or by the file-input checks. No claim covers `captureStream`, which is a different method if that unit already exists, or indirect paths.

## Boundary and threat considerations

The relevant surface is `getDisplayMedia` and the `MediaStream` it returns. A shared tab includes the textarea. Frames can be copied out. This preview does not record or share the screen. Screen capture is not permission to export the draft as video.

`getDisplayMedia` stays outside Slice 1. A future proposal must separately name what may be captured and where the frames may go. Do not treat U474 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M475-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getDisplayMedia`.
- Add an inert fixture that calls `getDisplayMedia` and does not call `getUserMedia`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `captureStream` unless that name is also guarded, and do not cover indirect paths.

M475-01 does not authorize checker or test edits, screen capture, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getDisplayMedia` absence.
- **INFERRED:** no getDisplayMedia-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, capture, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M475-01 remains owner-gated.

**Unit 475 result:** a distinct `getDisplayMedia` boundary is documented. Do not implement M475-01 without owner approval.
