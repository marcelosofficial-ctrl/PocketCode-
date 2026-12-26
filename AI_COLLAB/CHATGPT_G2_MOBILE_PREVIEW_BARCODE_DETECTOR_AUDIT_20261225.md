# Unit 674 — BarcodeDetector boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `BarcodeDetector`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize barcode detection.

`new BarcodeDetector().detect(source)` reads barcodes and QR codes from an image or a video frame. The preview does not detect barcodes.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`BarcodeDetector` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `BarcodeDetector` pattern.
2. The test module has no BarcodeDetector fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `BarcodeDetector` use.
4. `SECURITY.md` does not define a barcode policy.

**VERIFIED:** no `BarcodeDetector` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `BarcodeDetector.detect` call is not covered by a camera check that does not exist in these bytes. No claim covers `getUserMedia` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `BarcodeDetector`. A QR code in a frame can contain a URL or a token. Script can then act on that text. This preview does not scan images. A barcode detector is not permission to read codes from the camera or from a file.

`BarcodeDetector` stays outside Slice 1. A future proposal must separately name `getUserMedia`. Do not treat a file name as this constructor.

Upstream specification and browser support were **NOT RESEARCHED**.

## M674-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `BarcodeDetector`.
- Add an inert fixture that constructs a `BarcodeDetector` and does not call `getUserMedia`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `getUserMedia` unless that name is added, and do not cover indirect paths.

M674-01 does not authorize checker or test edits, barcode scanning, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `BarcodeDetector` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no BarcodeDetector-specific direct guard. `getUserMedia` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, barcodes, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M674-01 remains owner-gated.

**Unit 674 result:** a distinct `BarcodeDetector` boundary is documented. Do not implement M674-01 without owner approval.
