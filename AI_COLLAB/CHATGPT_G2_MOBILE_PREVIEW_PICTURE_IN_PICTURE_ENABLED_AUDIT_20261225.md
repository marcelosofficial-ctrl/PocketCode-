# Unit 444 — pictureInPictureEnabled boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `pictureInPictureEnabled`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a picture-in-picture capability check.

`document.pictureInPictureEnabled` is a boolean. It says whether the browser currently allows picture-in-picture. U433 is the request. U440 is the exit. U423 is the element already in the floating window. The boolean matches none of those. The preview has no video element.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`pictureInPictureEnabled` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `pictureInPictureEnabled` pattern.
2. The test module has no picture-in-picture capability fixture. Not a test run.
3. The preview does not read the boolean. It has no video element.
4. `SECURITY.md` does not define a picture-in-picture capability policy.

**VERIFIED:** no `pictureInPictureEnabled` guard, fixture, preview read, or SECURITY policy was found.

**INFERRED:** a future read of `document.pictureInPictureEnabled` is not covered by U423, U433, or U440. No claim covers the `enterpictureinpicture` event, which was not this property, or indirect paths.

## Boundary and threat considerations

The relevant surface is the boolean. Script can branch on whether a floating video window is available. This preview does not play video, so the answer does not matter. A capability flag is not permission to open picture-in-picture.

`pictureInPictureEnabled` stays outside Slice 1. A future proposal must separately name why the page would ask. Do not treat U433 as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M444-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `pictureInPictureEnabled`.
- Add an inert fixture that reads it and does not call `requestPictureInPicture`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `enterpictureinpicture` unless that name is added, and do not cover indirect paths.

M444-01 does not authorize checker or test edits, picture-in-picture, video, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `pictureInPictureEnabled` absence; no video element.
- **INFERRED:** no pictureInPictureEnabled-specific direct guard.
- **UNKNOWN:** what current browsers return, and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, video, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M444-01 remains owner-gated.

**Unit 444 result:** a distinct `pictureInPictureEnabled` boundary is documented. Do not implement M444-01 without owner approval.
