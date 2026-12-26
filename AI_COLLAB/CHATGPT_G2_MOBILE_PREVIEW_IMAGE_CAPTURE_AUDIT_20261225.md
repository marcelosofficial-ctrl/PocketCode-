# Unit 689 — ImageCapture boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `ImageCapture`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize image capture.

`new ImageCapture(track).takePhoto()` takes a still photo from a camera track. U640 covered `MediaRecorder`. `getUserMedia` was not this constructor. The preview does not take a photo.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`ImageCapture` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `ImageCapture` pattern.
2. The test module has no ImageCapture fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `ImageCapture` use.
4. `SECURITY.md` does not define an image-capture policy.

**VERIFIED:** no `ImageCapture` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new ImageCapture` call is not covered by U640. No claim covers `getUserMedia` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `ImageCapture`. A photo from the camera can include the room, a face, or a document. This preview does not take photos. Image capture is not permission to photograph.

`ImageCapture` stays outside Slice 1. A future proposal must separately name `getUserMedia`. Do not treat U640 as this constructor.

Upstream specification and browser support were **NOT RESEARCHED**.

## M689-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `ImageCapture`.
- Add an inert fixture that constructs an `ImageCapture` and does not construct a `MediaRecorder`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `getUserMedia` unless that name is added, and do not cover indirect paths.

M689-01 does not authorize checker or test edits, photos, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `ImageCapture` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no ImageCapture-specific direct guard. `getUserMedia` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, camera, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M689-01 remains owner-gated.

**Unit 689 result:** a distinct `ImageCapture` boundary is documented. Do not implement M689-01 without owner approval.
