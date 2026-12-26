# Unit 550 — CompressionStream boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `CompressionStream`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize compressing the draft.

`new CompressionStream('gzip')` compresses a stream of bytes. `DecompressionStream` was absent in an earlier scan of these pins and is not this constructor. Compression does not itself send the bytes. The checker forbids `\bfetch\s*\(`. That pattern does not spell `CompressionStream`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`CompressionStream` was re-scanned across those bytes on 2026-12-26. The checker contains a `fetch(` pattern.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `CompressionStream` pattern. It does forbid `\bfetch\s*\(`.
2. The test module has no CompressionStream fixture. Not a test run.
3. The preview does not compress the draft.
4. `SECURITY.md` does not define a compression policy.

**VERIFIED:** no `CompressionStream` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new CompressionStream('gzip')` call is not covered by the `fetch(` ban. No claim covers `DecompressionStream` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `CompressionStream`. The draft can be turned into a gzip blob before some other step stores or sends it. The compressed form is harder to spot in a later payload. This preview keeps the draft as text in the textarea. Compression is not permission to repackage it.

`CompressionStream` stays outside Slice 1. A future proposal must separately name `DecompressionStream` and any send step. Do not treat the `fetch(` ban as this constructor.

Upstream specification and browser support were **NOT RESEARCHED**.

## M550-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `CompressionStream`.
- Add an inert fixture that constructs a `CompressionStream` and does not call `fetch(` or construct a `DecompressionStream`.
- Keep the existing fetch ban.
- State that lexical checks do not cover `DecompressionStream` unless that name is added, and do not cover indirect paths.

M550-01 does not authorize checker or test edits, compression, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `CompressionStream` absence; `fetch(` ban exists.
- **INFERRED:** no CompressionStream-specific direct guard. `DecompressionStream` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, compression, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M550-01 remains owner-gated.

**Unit 550 result:** a distinct `CompressionStream` boundary is documented. Do not implement M550-01 without owner approval.
