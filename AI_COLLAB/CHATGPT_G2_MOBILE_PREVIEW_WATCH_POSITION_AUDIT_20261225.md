# Unit 506 — watchPosition boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `watchPosition`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a continuous location watch.

`navigator.geolocation.watchPosition()` keeps delivering positions until `clearWatch`. U496 covered `getCurrentPosition`, which is one reading. This method is the ongoing watch. `clearWatch` was not this method.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`watchPosition` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `watchPosition` pattern.
2. The test module has no watchPosition fixture. Not a test run.
3. The preview does not watch the device position.
4. `SECURITY.md` does not define a location-watch policy.

**VERIFIED:** no `watchPosition` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `watchPosition` call is not covered by U496. No claim covers `clearWatch` as a completed unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `watchPosition`. After one grant, the page can receive a stream of coordinates as the phone moves. That is more than a single lookup. This preview has no map. A location watch is not permission to track the phone.

`watchPosition` stays outside Slice 1. A future proposal must separately name `clearWatch` and whether any coordinate may be stored or sent. Do not treat U496 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M506-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `watchPosition` that does not rely on `getCurrentPosition`.
- Add an inert fixture that calls `watchPosition` and does not call `getCurrentPosition`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `clearWatch` unless that name is added, and do not cover indirect paths.

M506-01 does not authorize checker or test edits, location tracking, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `watchPosition` absence.
- **INFERRED:** no watchPosition-specific direct guard. `clearWatch` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, location, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M506-01 remains owner-gated.

**Unit 506 result:** a distinct `watchPosition` boundary is documented. Do not implement M506-01 without owner approval.
