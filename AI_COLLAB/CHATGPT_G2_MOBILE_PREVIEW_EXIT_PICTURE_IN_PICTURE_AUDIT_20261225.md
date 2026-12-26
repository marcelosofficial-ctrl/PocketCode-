# Unit 440 — exitPictureInPicture boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `exitPictureInPicture`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize picture-in-picture exits.

`document.exitPictureInPicture()` exits picture-in-picture mode. It is the exit side of the Picture-in-Picture API. Distinct from U433 `requestPictureInPicture` and U423 `pictureInPictureElement`. The checker's bans do not name this method. The preview has no video elements.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`exitPictureInPicture` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `exitPictureInPicture` pattern.
2. The test module has no exitPictureInPicture fixture. Not a test run.
3. The preview does not exit picture-in-picture. No video elements are present.
4. `SECURITY.md` does not define a picture-in-picture-exit policy.

**VERIFIED:** no exitPictureInPicture guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.exitPictureInPicture()` call in inline script is not covered by existing bans or by U433. No claim covers the request path.

## Boundary and threat considerations

The relevant surface is exiting picture-in-picture. The preview is a static intake page with no video or media elements. A scripted exit is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. Picture-in-picture is a privileged floating mode the intake design does not require.

exitPictureInPicture stays outside Slice 1. A future proposal must separately name why a picture-in-picture exit would be required. Do not treat U433 or U423 as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M440-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `exitPictureInPicture`.
- Add an inert fixture that calls `exitPictureInPicture` and does not call `requestPictureInPicture`.
- Keep a positive control that ordinary `textContent` updates remain allowed.
- State that lexical checks do not cover the request path unless that unit is considered.

M440-01 does not authorize checker or test edits, picture-in-picture exits, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `exitPictureInPicture` absence.
- **INFERRED:** no exitPictureInPicture-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M440-01 remains owner-gated.

**Unit 440 result:** a distinct `exitPictureInPicture` boundary is documented. Do not implement M440-01 without owner approval.
