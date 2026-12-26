# Unit 684 — FaceDetector boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `FaceDetector`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize face detection.

`new FaceDetector().detect(source)` finds faces in an image or a video frame. U674 covered `BarcodeDetector`, which reads codes. This constructor finds faces. The preview does not detect faces.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`FaceDetector` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `FaceDetector` pattern.
2. The test module has no FaceDetector fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `FaceDetector` use.
4. `SECURITY.md` does not define a face-detection policy.

**VERIFIED:** no `FaceDetector` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `FaceDetector.detect` call is not covered by U674. No claim covers `getUserMedia` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `FaceDetector`. A frame can be turned into face boxes, including landmarks. That is biometric information, not the draft. This preview does not scan faces. Face detection is not permission to look for a face.

`FaceDetector` stays outside Slice 1. A future proposal must separately name `getUserMedia`. Do not treat U674 as this constructor.

Upstream specification and browser support were **NOT RESEARCHED**.

## M684-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `FaceDetector`.
- Add an inert fixture that constructs a `FaceDetector` and does not construct a `BarcodeDetector`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `getUserMedia` unless that name is added, and do not cover indirect paths.

M684-01 does not authorize checker or test edits, face detection, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `FaceDetector` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no FaceDetector-specific direct guard. `getUserMedia` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, faces, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M684-01 remains owner-gated.

**Unit 684 result:** a distinct `FaceDetector` boundary is documented. Do not implement M684-01 without owner approval.
