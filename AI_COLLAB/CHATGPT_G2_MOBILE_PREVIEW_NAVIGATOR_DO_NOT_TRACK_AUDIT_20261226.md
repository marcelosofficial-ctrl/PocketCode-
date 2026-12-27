# Unit 810 — navigator.doNotTrack boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.doNotTrack`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize navigator.doNotTrack access.

`navigator.doNotTrack` returns the user's do-not-track preference. It is distinct from U809 `performance.timeOrigin` and U762 `userAgent`. The preview does not read the do-not-track preference.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.doNotTrack` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `doNotTrack` pattern.
2. The test module has no navigator.doNotTrack fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `doNotTrack` use.
4. `SECURITY.md` does not define a navigator.doNotTrack policy.

**VERIFIED:** no `navigator.doNotTrack` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.doNotTrack` read is not covered by U762 or by existing bans. No claim covers `document.baseURI` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.doNotTrack`. Script can read the do-not-track preference, which can contribute to privacy observations. This preview does not read the do-not-track preference. Reading the do-not-track preference is not permission to adapt tracking behavior or observe user settings.

`navigator.doNotTrack` stays outside Slice 1. A future proposal must separately name `document.baseURI`. Do not treat U762 or ordinary navigator access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M810-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `doNotTrack`.
- Add an inert fixture that reads `navigator.doNotTrack` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `userAgent` or `baseURI` unless those names are added, and do not cover indirect paths.

M810-01 does not authorize checker or test edits, navigator.doNotTrack access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `doNotTrack` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no navigator.doNotTrack-specific direct guard. `document.baseURI` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, navigator.doNotTrack, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M810-01 remains owner-gated.

**Unit 810 result:** a distinct `navigator.doNotTrack` boundary is documented. Do not implement M810-01 without owner approval.
