# Unit 433 — requestPictureInPicture boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `requestPictureInPicture`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize picture-in-picture requests.

`element.requestPictureInPicture()` requests that a video element enter picture-in-picture mode. It is the request side of the Picture-in-Picture API. Distinct from U423 `pictureInPictureElement` (the read). The checker's bans do not name this method. The preview has no video elements.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`requestPictureInPicture` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `requestPictureInPicture` pattern.
2. The test module has no requestPictureInPicture fixture. Not a test run.
3. The preview does not request picture-in-picture. No video elements are present.
4. `SECURITY.md` does not define a picture-in-picture request policy.

**VERIFIED:** no requestPictureInPicture guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `element.requestPictureInPicture()` call in inline script is not covered by existing bans or by U423. No claim covers the exit path.

## Boundary and threat considerations

The relevant surface is requesting picture-in-picture. The preview is a static intake page with no video or media elements. A scripted request is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. Picture-in-picture is a privileged floating mode the intake design does not require.

requestPictureInPicture stays outside Slice 1. A future proposal must separately name why a picture-in-picture request would be required. Do not treat U423 as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M433-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `requestPictureInPicture`.
- Add an inert fixture that calls `requestPictureInPicture` and does not read `pictureInPictureElement`.
- Keep a positive control that ordinary `textContent` updates remain allowed.
- State that lexical checks do not cover the exit path unless that unit is added.

M433-01 does not authorize checker or test edits, picture-in-picture requests, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `requestPictureInPicture` absence.
- **INFERRED:** no requestPictureInPicture-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M433-01 remains owner-gated.

**Unit 433 result:** a distinct `requestPictureInPicture` boundary is documented. Do not implement M433-01 without owner approval.
