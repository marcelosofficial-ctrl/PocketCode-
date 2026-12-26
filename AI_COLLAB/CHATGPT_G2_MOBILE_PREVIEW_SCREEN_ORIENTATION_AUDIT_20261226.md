# Unit 739 — screen.orientation boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `screen.orientation`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize screen-orientation access.

`screen.orientation` provides the current orientation and methods such as `lock` and `unlock`. The preview does not access screen orientation.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`screen.orientation` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `screen.orientation` pattern.
2. The test module has no screen.orientation fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `screen.orientation` use.
4. `SECURITY.md` does not define a screen.orientation policy.

**VERIFIED:** no `screen.orientation` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `screen.orientation` access is not covered by existing bans. No claim covers the `orientationchange` event as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `screen.orientation`. Script can read or lock the screen orientation. This preview does not access screen orientation. Accessing screen orientation is not permission to lock or unlock the orientation of the device.

`screen.orientation` stays outside Slice 1. A future proposal must separately name the `orientationchange` event. Do not treat ordinary screen access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M739-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `screen.orientation`.
- Add an inert fixture that references `screen.orientation` and does not call `lock` or `unlock`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover the `orientationchange` event unless that name is added, and do not cover indirect paths.

M739-01 does not authorize checker or test edits, screen-orientation access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `screen.orientation` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no screen.orientation-specific direct guard. The `orientationchange` event was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, orientation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M739-01 remains owner-gated.

**Unit 739 result:** a distinct `screen.orientation` boundary is documented. Do not implement M739-01 without owner approval.
