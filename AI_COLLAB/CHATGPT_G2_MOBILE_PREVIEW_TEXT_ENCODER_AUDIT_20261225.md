# Unit 531 — TextEncoder boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `TextEncoder`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize TextEncoder.

`new TextEncoder().encode(text)` converts a string to a Uint8Array of UTF-8 bytes. It is part of the Encoding API. Distinct from ordinary string handling. The checker's bans do not name this constructor. The preview does not encode text to bytes.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`TextEncoder` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `TextEncoder` pattern.
2. The test module has no TextEncoder fixture. Not a test run.
3. The preview does not encode text to bytes. The draft stays as a string.
4. `SECURITY.md` does not define a TextEncoder policy.

**VERIFIED:** no TextEncoder guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new TextEncoder()` in inline script is not covered by existing bans. No claim covers TextDecoder.

## Boundary and threat considerations

The relevant surface is encoding strings to UTF-8 bytes. The preview is a static intake page with no need for byte encoding. A scripted encoder is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. TextEncoder can produce byte arrays the intake design does not require.

TextEncoder stays outside Slice 1. A future proposal must separately name why byte encoding would be required. Do not treat ordinary strings as this constructor.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M531-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `TextEncoder`.
- Add an inert fixture that constructs `TextEncoder` and does not use TextDecoder.
- Keep a positive control that ordinary string handling remains allowed.
- State that lexical checks do not cover TextDecoder unless that unit is added.

M531-01 does not authorize checker or test edits, TextEncoder, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `TextEncoder` absence.
- **INFERRED:** no TextEncoder-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M531-01 remains owner-gated.

**Unit 531 result:** a distinct `TextEncoder` boundary is documented. Do not implement M531-01 without owner approval.
