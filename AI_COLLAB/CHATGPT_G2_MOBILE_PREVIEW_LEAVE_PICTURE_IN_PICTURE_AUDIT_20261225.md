# Unit 448 — leavepictureinpicture boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not listen for `leavepictureinpicture`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize picture-in-picture leave events.

The `leavepictureinpicture` event fires on a video element when it leaves picture-in-picture mode. It is the leave side of the Picture-in-Picture API. Distinct from U440 `exitPictureInPicture` (the call) and U433 `requestPictureInPicture`. The checker's bans do not name this event. The preview has no video elements.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`leavepictureinpicture` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `leavepictureinpicture` pattern.
2. The test module has no leavepictureinpicture fixture. Not a test run.
3. The preview does not listen for leavepictureinpicture. No video elements are present.
4. `SECURITY.md` does not define a leavepictureinpicture policy.

**VERIFIED:** no leavepictureinpicture guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `addEventListener("leavepictureinpicture", ...)` in inline script is not covered by existing bans or by U440. No claim covers the enter event.

## Boundary and threat considerations

The relevant surface is listening for the leave-picture-in-picture event. The preview is a static intake page with no video or media elements. A scripted listener is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. Picture-in-picture is a privileged floating mode the intake design does not require.

leavepictureinpicture stays outside Slice 1. A future proposal must separately name why a leave-picture-in-picture listener would be required. Do not treat U440 or U433 as this event.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M448-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `leavepictureinpicture`.
- Add an inert fixture that listens for `leavepictureinpicture` and does not call `exitPictureInPicture`.
- Keep a positive control that ordinary `textContent` updates remain allowed.
- State that lexical checks do not cover the enter event unless that unit is added.

M448-01 does not authorize checker or test edits, picture-in-picture listeners, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `leavepictureinpicture` absence.
- **INFERRED:** no leavepictureinpicture-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M448-01 remains owner-gated.

**Unit 448 result:** a distinct `leavepictureinpicture` boundary is documented. Do not implement M448-01 without owner approval.
