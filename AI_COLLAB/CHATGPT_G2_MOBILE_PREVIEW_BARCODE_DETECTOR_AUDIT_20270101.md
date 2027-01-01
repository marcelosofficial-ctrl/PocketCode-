# Unit 1024 — BarcodeDetector boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Barcode Detection API. `BarcodeDetector` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize barcode scanning.

`new BarcodeDetector` lets script detect barcodes from images or camera frames. That can process visual data after static checks have passed. It is distinct from ordinary canvas drawing.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `BarcodeDetector` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `BarcodeDetector` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch barcode detection made later.
2. The test module has no BarcodeDetector fixture. Not a test run.
3. The preview script does not construct a `BarcodeDetector`.
4. `SECURITY.md` does not define a barcode policy.

**VERIFIED:** no `BarcodeDetector` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new BarcodeDetector()` call in inline script is not covered by a barcode prohibition. The existing bans can still fail if those names appear. No claim covers ordinary canvas drawing.

## Boundary and threat considerations

The relevant surface is `detector.detect(image)`. A script can extract barcode data from images. The preview's safety argument depends on no visual analysis beyond the current page.

Barcode detection stays outside Slice 1. A future proposal must separately name which images may be scanned and how the no-analysis boundary remains in force. Do not treat canvas drawing as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1024-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `BarcodeDetector`.
- Add an inert fixture that constructs a BarcodeDetector without detecting.
- Keep a positive control that the existing canvas drawing remains allowed.
- State that lexical checks do not cover ordinary canvas.

M1024-01 does not authorize checker or test edits, barcodes, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `BarcodeDetector` absence.
- **INFERRED:** no barcode-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, barcode, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1024-01 remains owner-gated.

**Unit 1024 result:** a distinct `BarcodeDetector` boundary is documented. Do not implement M1024-01 without owner approval.
