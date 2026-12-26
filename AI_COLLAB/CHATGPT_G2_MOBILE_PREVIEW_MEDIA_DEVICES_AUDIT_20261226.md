# Unit 736 — mediaDevices boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.mediaDevices`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize media-device access.

`navigator.mediaDevices.getUserMedia(constraints)` and related methods request camera, microphone, or screen access. The preview does not access media devices.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.mediaDevices` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `mediaDevices` pattern.
2. The test module has no mediaDevices fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `mediaDevices` use.
4. `SECURITY.md` does not define a mediaDevices policy.

**VERIFIED:** no `mediaDevices` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.mediaDevices` call is not covered by existing bans. No claim covers other media APIs as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.mediaDevices`. Script can request camera, microphone, or screen access. This preview does not access media devices. Accessing media devices is not permission to capture media that could include the draft or the environment.

`navigator.mediaDevices` stays outside Slice 1. A future proposal must separately name other media APIs. Do not treat ordinary navigator access as this interface.

Upstream specification and browser support were **NOT RESEARCHED**.

## M736-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `mediaDevices`.
- Add an inert fixture that references `navigator.mediaDevices` and does not call `getUserMedia`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other media APIs unless those names are added, and do not cover indirect paths.

M736-01 does not authorize checker or test edits, media-device access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `mediaDevices` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no mediaDevices-specific direct guard. Other media APIs were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, media, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M736-01 remains owner-gated.

**Unit 736 result:** a distinct `mediaDevices` boundary is documented. Do not implement M736-01 without owner approval.
