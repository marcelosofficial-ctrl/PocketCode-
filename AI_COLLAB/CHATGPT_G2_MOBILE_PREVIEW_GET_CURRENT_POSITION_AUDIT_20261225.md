# Unit 496 — getCurrentPosition boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `getCurrentPosition`. `navigator.geolocation` and `getCurrentPosition` are absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a location read.

`navigator.geolocation.getCurrentPosition()` asks for the device's position. `watchPosition` was also absent in the same scan and is not this method. The preview does not need a location to list file names and sizes.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.geolocation` and `getCurrentPosition` were re-scanned across those bytes on 2026-12-26. Numbers U490–U495 were left unused because the previous handoff had queued editing APIs.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `geolocation` pattern and no `getCurrentPosition` pattern.
2. The test module has no geolocation fixture. Not a test run.
3. The preview does not request a position.
4. `SECURITY.md` does not define a location policy.

**VERIFIED:** no geolocation guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `getCurrentPosition` call is not covered by the file-input checks. No claim covers `watchPosition` as a completed unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `getCurrentPosition`. A grant returns coordinates, accuracy, and a timestamp. That is the user's place, not a file. This preview has no map and no location feature. A position read is not permission to locate the phone.

`getCurrentPosition` stays outside Slice 1. A future proposal must separately name `watchPosition` and whether any coordinate may be stored or sent. Do not treat the file picker as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M496-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getCurrentPosition`.
- Add an inert fixture that calls `navigator.geolocation.getCurrentPosition` and does not use the file input.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `watchPosition` unless that name is added, and do not cover indirect paths.

M496-01 does not authorize checker or test edits, location access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.geolocation` and `getCurrentPosition` absence.
- **INFERRED:** no getCurrentPosition-specific direct guard. `watchPosition` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, location, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M496-01 remains owner-gated.

**Unit 496 result:** a distinct `getCurrentPosition` boundary is documented. Do not implement M496-01 without owner approval.
