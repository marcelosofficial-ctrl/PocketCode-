# Unit 251 — Shape Detection API boundary audit

Date: 2026-12-24  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Shape Detection API. The checker has no `BarcodeDetector`, `FaceDetector`, or `TextDetector` pattern, the tests have no shape-detection fixture, and `SECURITY.md` has no camera-inference or on-device vision policy. The checker scans inline script text only.

Shape Detection is a distinct local-inference boundary. It can scan images or video frames for barcodes, faces, or text. That is separate from U212 media capture, which concerns acquiring a camera or microphone, and from the metadata-only file picker. It is unused in the preview, and this audit does not authorize it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `BarcodeDetector`, `FaceDetector`, or `TextDetector` pattern.
2. The test module has no inspected shape-detection identifier and no fixture for `detect()`, face landmarks, barcode raw values, or text blocks. Not a test run.
3. The preview does not run a detector on an image, canvas, or video frame. Selected files are filename and size only.
4. `SECURITY.md` does not define an on-device vision, barcode, face, or OCR policy.

**VERIFIED:** no shape-detection-specific guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future direct detector constructor in inline script is not covered by a shape-detection-specific prohibition. Other predicates may still reject some mutations. No claim covers indirect paths or a future off-device vision service.

## Boundary and threat considerations

The relevant surface is `BarcodeDetector`, `FaceDetector`, and `TextDetector`, including `getSupportedFormats()` where present and `detect(source)`. Results can include raw barcode payloads, face bounding boxes or landmarks, and recognized text. Those are derived personal or credential-bearing data even when detection stays on the device. A browser detector is not an application decision about which image source is allowed, whether faces may be detected, how long results are kept, or whether a payload may enter a task, report, or network path.

This intake preview does not inspect file contents and does not need barcode, face, or OCR detection. It stays outside Slice 1. A future proposal must separately name the detector, the image source, result fields, bounds, retention, and whether any value may leave the page. Do not treat a camera-permission audit as coverage for this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M251-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider forbidden patterns for `BarcodeDetector`, `FaceDetector`, and `TextDetector`.
- Add inert fixtures for each constructor and a `detect` call.
- Keep a positive control that the metadata-only file inventory remains allowed.
- State that lexical checks do not cover indirect paths.

M251-01 does not authorize checker or test edits, camera use, detection, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; identifier absence in the four files.
- **INFERRED:** no shape-detection-specific direct guard in the checker tuple.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, detector, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M251-01 remains owner-gated.

**Unit 251 result:** a distinct Shape Detection boundary is documented. Do not implement M251-01 without owner approval.
