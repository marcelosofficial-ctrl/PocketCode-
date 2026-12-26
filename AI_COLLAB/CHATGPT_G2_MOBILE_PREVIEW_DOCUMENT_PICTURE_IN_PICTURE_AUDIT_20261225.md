# Unit 628 — documentPictureInPicture boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `documentPictureInPicture`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a document picture-in-picture window.

`documentPictureInPicture.requestWindow()` opens an always-on-top window that can hold page content. A `pictureInPictureElement` file already exists and is the video picture-in-picture element, not this window. The preview does not open one.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`documentPictureInPicture` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `documentPictureInPicture` pattern.
2. The test module has no documentPictureInPicture fixture. Not a test run.
3. The preview does not call `documentPictureInPicture.requestWindow`.
4. `SECURITY.md` does not define a document picture-in-picture policy.

**VERIFIED:** no `documentPictureInPicture` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `documentPictureInPicture.requestWindow()` call is not covered by a `pictureInPictureElement` audit that does not spell this name. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `documentPictureInPicture`. The new window can show the draft on top of other apps. This preview stays in its own tab. A document picture-in-picture window is not permission to pop the draft out.

`documentPictureInPicture` stays outside Slice 1. A future proposal must keep it separate from video picture-in-picture. Do not treat a `pictureInPictureElement` audit as this object.

Upstream specification and browser support were **NOT RESEARCHED**.

## M628-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `documentPictureInPicture`.
- Add an inert fixture that calls `documentPictureInPicture.requestWindow` and does not read `pictureInPictureElement`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M628-01 does not authorize checker or test edits, picture-in-picture windows, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `documentPictureInPicture` absence.
- **INFERRED:** no documentPictureInPicture-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, picture-in-picture, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M628-01 remains owner-gated.

**Unit 628 result:** a distinct `documentPictureInPicture` boundary is documented. Do not implement M628-01 without owner approval.
