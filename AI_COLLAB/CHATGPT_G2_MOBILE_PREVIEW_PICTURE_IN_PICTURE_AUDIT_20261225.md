# Unit 308 — document.pictureInPictureElement boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use Picture-in-Picture. `document.pictureInPictureElement` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize picture-in-picture.

`element.requestPictureInPicture` and `document.pictureInPictureElement` let script open a floating video window. That can create an additional surface after static checks have passed. It is distinct from ordinary video elements and from `window.open`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `pictureInPictureElement` was re-scanned on 2026-12-25 and remains absent. The prior window.open unit does not cover this API.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `pictureInPicture` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch picture-in-picture requests made later.
2. The test module has no picture-in-picture fixture. Not a test run.
3. The preview script does not access `document.pictureInPictureElement` or call `requestPictureInPicture`.
4. `SECURITY.md` does not define a picture-in-picture policy.

**VERIFIED:** no `pictureInPictureElement` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `requestPictureInPicture` call in inline script is not covered by a picture-in-picture prohibition. The existing bans can still fail if those names appear in the source text. No claim covers ordinary video or window.open.

## Boundary and threat considerations

The relevant surface is `element.requestPictureInPicture()`. A script can open a floating window that outlives the main page interaction. The preview's safety argument depends on the page remaining the only surface.

Picture-in-Picture stays outside Slice 1. A future proposal must separately name which media may enter picture-in-picture and how the single-page boundary remains in force. Do not treat the window.open ban as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M308-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `pictureInPicture` or `requestPictureInPicture`.
- Add an inert fixture that checks `document.pictureInPictureElement` without requesting it.
- Keep a positive control that the existing dynamic-code bans remain in force.
- State that lexical checks do not cover window.open or indirect paths.

M308-01 does not authorize checker or test edits, picture-in-picture, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `pictureInPictureElement` absence.
- **INFERRED:** no picture-in-picture-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, picture-in-picture, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M308-01 remains owner-gated.

**Unit 308 result:** a distinct `document.pictureInPictureElement` boundary is documented. Do not implement M308-01 without owner approval.
