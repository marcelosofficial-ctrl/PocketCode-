# Unit 534 — TextDecoder boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `TextDecoder`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize TextDecoder.

`new TextDecoder().decode(buffer)` converts a Uint8Array of UTF-8 bytes to a string. It is part of the Encoding API. Distinct from U531 `TextEncoder`. The checker's bans do not name this constructor. The preview does not decode bytes to text.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`TextDecoder` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `TextDecoder` pattern.
2. The test module has no TextDecoder fixture. Not a test run.
3. The preview does not decode bytes to text. The draft stays as a string.
4. `SECURITY.md` does not define a TextDecoder policy.

**VERIFIED:** no TextDecoder guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new TextDecoder()` in inline script is not covered by existing bans or by U531. No claim covers other encoding APIs.

## Boundary and threat considerations

The relevant surface is decoding UTF-8 bytes to strings. The preview is a static intake page with no need for byte decoding. A scripted decoder is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. TextDecoder can interpret byte arrays the intake design does not require.

TextDecoder stays outside Slice 1. A future proposal must separately name why byte decoding would be required. Do not treat U531 as this constructor.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M534-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `TextDecoder`.
- Add an inert fixture that constructs `TextDecoder` and does not use TextEncoder.
- Keep a positive control that ordinary string handling remains allowed.
- State that lexical checks do not cover TextEncoder unless that unit is considered.

M534-01 does not authorize checker or test edits, TextDecoder, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `TextDecoder` absence.
- **INFERRED:** no TextDecoder-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M534-01 remains owner-gated.

**Unit 534 result:** a distinct `TextDecoder` boundary is documented. Do not implement M534-01 without owner approval.
