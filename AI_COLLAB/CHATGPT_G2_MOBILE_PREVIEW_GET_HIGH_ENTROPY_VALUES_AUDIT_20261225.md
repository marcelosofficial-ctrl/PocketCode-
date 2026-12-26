# Unit 618 — getHighEntropyValues boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `getHighEntropyValues`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a high-entropy client-hints call.

`navigator.userAgentData.getHighEntropyValues(hints)` can return the full browser version, the CPU architecture, the platform version, and the device model. A `userAgentData` file already exists and is not this method. U513 covered `navigator.userAgent`. The preview does not call `getHighEntropyValues`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`getHighEntropyValues` was re-scanned across those bytes on 2026-12-26. Live HEAD before this batch was `0b0cfdd0518c7b4b93fb77b149fd14d14a4cc8fd`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getHighEntropyValues` pattern.
2. The test module has no getHighEntropyValues fixture. Not a test run.
3. The preview does not call `getHighEntropyValues`.
4. `SECURITY.md` does not define a high-entropy client-hints policy.

**VERIFIED:** no `getHighEntropyValues` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `getHighEntropyValues()` call is not spelled by U513. No claim that an existing `userAgentData` file names this method. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `getHighEntropyValues`. The returned model and architecture can identify the phone more closely than a short user-agent string. This preview does not ask. A high-entropy call is not permission to fingerprint the device.

`getHighEntropyValues` stays outside Slice 1. A future proposal must keep it separate from `navigator.userAgent`. Do not treat U513 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M618-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getHighEntropyValues`.
- Add an inert fixture that calls `getHighEntropyValues` and does not read `navigator.userAgent`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M618-01 does not authorize checker or test edits, client hints, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getHighEntropyValues` absence.
- **INFERRED:** no getHighEntropyValues-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, client hints, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M618-01 remains owner-gated.

**Unit 618 result:** a distinct `getHighEntropyValues` boundary is documented. Do not implement M618-01 without owner approval.
