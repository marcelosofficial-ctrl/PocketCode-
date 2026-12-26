# Unit 521 — performance.now boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `performance.now`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a high-resolution timestamp.

`performance.now()` returns milliseconds since the time origin, with a finer clock than `Date.now`. `performance.mark` was absent in an earlier scan of these pins and is not this method. The preview does not time itself.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`performance.now` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `performance.now` pattern.
2. The test module has no performance.now fixture. Not a test run.
3. The preview does not read a performance timestamp.
4. `SECURITY.md` does not define a performance-timing policy.

**VERIFIED:** no `performance.now` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `performance.now()` call is not covered by a `Date` check that does not exist in these bytes. No claim covers `performance.mark` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `performance.now`. The fine clock can time keystrokes or distinguish this device. The number can also be stored with the draft. This preview does not measure duration. A high-resolution clock is not permission to time the user.

`performance.now` stays outside Slice 1. A future proposal must separately name `performance.mark` and `performance.measure`. Do not treat `Date.now` as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M521-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `performance.now`.
- Add an inert fixture that calls `performance.now` and does not call `performance.mark`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `performance.mark` unless that name is added, and do not cover indirect paths.

M521-01 does not authorize checker or test edits, timing, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `performance.now` absence.
- **INFERRED:** no performance.now-specific direct guard. `performance.mark` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, timing, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M521-01 remains owner-gated.

**Unit 521 result:** a distinct `performance.now` boundary is documented. Do not implement M521-01 without owner approval.
