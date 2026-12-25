# Unit 282 — createImageBitmap boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `createImageBitmap`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize image decoding.

`createImageBitmap` decodes an image source into pixel data. The source can be a blob, a file, a canvas, or an image element. That is distinct from U244 EyeDropper, which samples a screen color, and from U251 Shape Detection, which looks for barcodes, faces, or text. The checker's bans on `FileReader` and on blob `text` / `arrayBuffer` / `stream` do not match `createImageBitmap`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `createImageBitmap` was re-scanned on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `createImageBitmap` pattern. It does forbid `FileReader` and `.text(`, `.arrayBuffer(`, and `.stream(`.
2. The test module has no `createImageBitmap` fixture. Not a test run.
3. The preview does not decode an image. Selected files are `.txt` and `.csv`, and only the name and size are kept.
4. `SECURITY.md` does not define an image-decode or bitmap policy.

**VERIFIED:** no `createImageBitmap` guard, fixture, preview use, or SECURITY policy was found. The blob-read bans are different rules.

**INFERRED:** a future direct `createImageBitmap` call in inline script is not covered by an image-bitmap prohibition. A follow-on `.text()` or `.arrayBuffer()` may still trip those separate bans. No claim covers pixels read back through a canvas, which is a different spelling, or indirect paths.

## Boundary and threat considerations

The relevant surface is `createImageBitmap(source, options)` and the resulting bitmap's width and height. Decoding is a content read. The preview's contract is that file contents are not read. An image bitmap can also be drawn to a canvas and sampled. A browser decoder is not permission to inspect a selected file or to turn a text draft into an image pipeline.

`createImageBitmap` stays outside Slice 1. A future proposal must separately name the source, whether pixels may be read back, and the byte bound. Do not treat EyeDropper, Shape Detection, or the blob-read bans as this coverage.

Upstream specification and browser support were **NOT RESEARCHED**.

## M282-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `createImageBitmap`.
- Add an inert fixture that calls it on a blob and does not use `.text(` or `.arrayBuffer(`.
- Keep a positive control that the metadata-only file inventory remains allowed.
- State that lexical checks do not cover canvas pixel reads unless that unit is added, and do not cover indirect paths.

M282-01 does not authorize checker or test edits, image decoding, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `createImageBitmap` absence; blob-read bans exist.
- **INFERRED:** no image-bitmap-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, decoder, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M282-01 remains owner-gated.

**Unit 282 result:** a distinct `createImageBitmap` boundary is documented. Do not implement M282-01 without owner approval.
