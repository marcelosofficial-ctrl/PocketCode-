# Unit 713 — btoa boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `btoa`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize base64 encoding.

`btoa(data)` encodes a binary string to base64. U712 covered `atob`. This function is the encoder. The preview does not encode base64.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`btoa` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `btoa` pattern.
2. The test module has no btoa fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `btoa` call.
4. `SECURITY.md` does not define a btoa policy.

**VERIFIED:** no `btoa` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `btoa(data)` call is not covered by U712. No claim covers other encoding methods as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `btoa`. Script can turn binary or text into a base64 string that could later be stored or transmitted. This preview does not encode base64. Encoding is not permission to hide the draft in a string.

`btoa` stays outside Slice 1. A future proposal must keep it separate from `atob`. Do not treat U712 as this function.

Upstream specification and browser support were **NOT RESEARCHED**.

## M713-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `btoa`.
- Add an inert fixture that calls `btoa` and does not call `atob`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other encoding methods unless those names are added, and do not cover indirect paths.

M713-01 does not authorize checker or test edits, base64 encoding, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `btoa` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no btoa-specific direct guard. Other encoding methods were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, encode, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M713-01 remains owner-gated.

**Unit 713 result:** a distinct `btoa` boundary is documented. Do not implement M713-01 without owner approval.
