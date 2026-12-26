# Unit 751 — pictureInPicture boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.pictureInPictureElement`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize picture-in-picture access.

`document.pictureInPictureElement` returns the element currently in picture-in-picture, or null. The preview does not read the picture-in-picture element.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.pictureInPictureElement` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `pictureInPictureElement` pattern.
2. The test module has no pictureInPictureElement fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `pictureInPictureElement` use.
4. `SECURITY.md` does not define a pictureInPictureElement policy.

**VERIFIED:** no `pictureInPictureElement` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.pictureInPictureElement` read is not covered by existing bans. No claim covers `requestPictureInPicture` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.pictureInPictureElement`. Script can detect whether an element is currently in picture-in-picture. This preview does not read the picture-in-picture element. Reading the picture-in-picture element is not permission to enter or exit picture-in-picture.

`document.pictureInPictureElement` stays outside Slice 1. A future proposal must separately name `requestPictureInPicture`. Do not treat ordinary document access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M751-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `pictureInPictureElement`.
- Add an inert fixture that reads `document.pictureInPictureElement` and does not call `requestPictureInPicture`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `requestPictureInPicture` unless that name is added, and do not cover indirect paths.

M751-01 does not authorize checker or test edits, picture-in-picture access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `pictureInPictureElement` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no pictureInPictureElement-specific direct guard. `requestPictureInPicture` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, picture-in-picture, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M751-01 remains owner-gated.

**Unit 751 result:** a distinct `pictureInPictureElement` boundary is documented. Do not implement M751-01 without owner approval.
