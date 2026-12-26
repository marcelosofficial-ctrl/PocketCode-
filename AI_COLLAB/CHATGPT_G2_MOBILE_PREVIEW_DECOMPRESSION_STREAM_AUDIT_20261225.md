# Unit 554 — DecompressionStream boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `DecompressionStream`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize DecompressionStream.

`new DecompressionStream(format)` creates a stream that decompresses gzip or deflate data. It is part of the Compression Streams API. Distinct from ordinary fetch. The checker's bans do not name this constructor. The preview does not decompress streams.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`DecompressionStream` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `DecompressionStream` pattern.
2. The test module has no DecompressionStream fixture. Not a test run.
3. The preview does not decompress streams. The draft stays as a string.
4. `SECURITY.md` does not define a DecompressionStream policy.

**VERIFIED:** no DecompressionStream guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new DecompressionStream(...)` in inline script is not covered by existing bans. No claim covers CompressionStream.

## Boundary and threat considerations

The relevant surface is decompressing compressed streams. The preview is a static intake page with no need for stream decompression. A scripted decompressor is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. DecompressionStream can process compressed data the intake design does not require.

DecompressionStream stays outside Slice 1. A future proposal must separately name why stream decompression would be required. Do not treat ordinary fetch as this constructor.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M554-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `DecompressionStream`.
- Add an inert fixture that constructs `DecompressionStream` and does not use CompressionStream.
- Keep a positive control that ordinary string handling remains allowed.
- State that lexical checks do not cover CompressionStream unless that unit is added.

M554-01 does not authorize checker or test edits, DecompressionStream, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `DecompressionStream` absence.
- **INFERRED:** no DecompressionStream-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M554-01 remains owner-gated.

**Unit 554 result:** a distinct `DecompressionStream` boundary is documented. Do not implement M554-01 without owner approval.
