# Unit 447 — enterpictureinpicture boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not listen for `enterpictureinpicture`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize an enter-picture-in-picture listener.

`enterpictureinpicture` fires on a video when it enters the floating window. U433 is the request method. U444 is the enabled boolean. U423 is the element already in that window. U440 is the exit method. The event name matches none of those. `leavepictureinpicture` was absent in the same scan and is not this unit. The preview has no video element.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`enterpictureinpicture` and `leavepictureinpicture` were re-scanned across those bytes on 2026-12-25. Both were absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `enterpictureinpicture` pattern.
2. The test module has no enter-picture-in-picture fixture. Not a test run.
3. The preview has no video element and does not listen for this event.
4. `SECURITY.md` does not define an enter-picture-in-picture policy.

**VERIFIED:** no `enterpictureinpicture` guard, fixture, preview listener, or SECURITY policy was found. `leavepictureinpicture` is also absent and is not this unit.

**INFERRED:** a future listener for `enterpictureinpicture` is not covered by U423, U433, U440, or U444. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is the `enterpictureinpicture` listener. It runs when a video starts floating, including if the browser enters that mode without this page's request. The handler can then read the video or the window. This preview has no video. An enter event is not permission to keep media in a floating window.

`enterpictureinpicture` stays outside Slice 1. A future proposal must separately name what the handler may do. Do not treat U433 as this event.

Upstream specification and browser support were **NOT RESEARCHED**.

## M447-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `enterpictureinpicture`.
- Add an inert fixture that listens for it and does not call `requestPictureInPicture` or read `pictureInPictureEnabled`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `leavepictureinpicture` unless that name is added, and do not cover indirect paths.

M447-01 does not authorize checker or test edits, picture-in-picture, video, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `enterpictureinpicture` and `leavepictureinpicture` absence; no video element.
- **INFERRED:** no enterpictureinpicture-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, video, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M447-01 remains owner-gated.

**Unit 447 result:** a distinct `enterpictureinpicture` boundary is documented. Do not implement M447-01 without owner approval.
