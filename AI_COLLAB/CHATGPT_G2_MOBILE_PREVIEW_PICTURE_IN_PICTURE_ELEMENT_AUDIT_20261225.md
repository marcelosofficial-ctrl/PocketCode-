# Unit 423 — pictureInPictureElement boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `pictureInPictureElement`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize picture-in-picture queries or requests.

`document.pictureInPictureElement` is a read-only property returning the element currently in picture-in-picture mode, or null. It is part of the Picture-in-Picture API. Distinct from U418 `fullscreenElement` and U419 `pointerLockElement`. The checker's bans do not name this property. `requestPictureInPicture` was not this unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`pictureInPictureElement` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `pictureInPictureElement` pattern.
2. The test module has no pictureInPictureElement fixture. Not a test run.
3. The preview does not query picture-in-picture state. No video elements are present.
4. `SECURITY.md` does not define a picture-in-picture policy.

**VERIFIED:** no pictureInPictureElement guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.pictureInPictureElement` read in inline script is not covered by existing bans. No claim covers `requestPictureInPicture`.

## Boundary and threat considerations

The relevant surface is reading the current picture-in-picture element. The preview is a static intake page with no video or media elements. A scripted read is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. Picture-in-picture is a privileged floating mode the intake design does not require.

pictureInPictureElement stays outside Slice 1. A future proposal must separately name why picture-in-picture status would be required. Do not treat absence of other document properties as this one.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M423-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `pictureInPictureElement`.
- Add an inert fixture that reads `document.pictureInPictureElement` and does not call other banned APIs.
- Keep a positive control that ordinary `textContent` updates remain allowed.
- State that lexical checks do not cover `requestPictureInPicture` unless that unit is added.

M423-01 does not authorize checker or test edits, picture-in-picture queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `pictureInPictureElement` absence.
- **INFERRED:** no pictureInPictureElement-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M423-01 remains owner-gated.

**Unit 423 result:** a distinct `pictureInPictureElement` boundary is documented. Do not implement M423-01 without owner approval.
