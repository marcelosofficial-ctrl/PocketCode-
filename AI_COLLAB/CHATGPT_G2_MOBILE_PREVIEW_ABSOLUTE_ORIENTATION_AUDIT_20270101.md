# Unit 1056 — AbsoluteOrientationSensor boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use AbsoluteOrientationSensor. `AbsoluteOrientationSensor` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize absolute-orientation access.

`new AbsoluteOrientationSensor` lets script read orientation relative to the Earth. That can collect sensor data after static checks have passed. It is distinct from deviceorientation and from ordinary events.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `AbsoluteOrientationSensor` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `AbsoluteOrientationSensor` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch absolute-orientation construction made later.
2. The test module has no AbsoluteOrientationSensor fixture. Not a test run.
3. The preview script does not construct an `AbsoluteOrientationSensor`.
4. `SECURITY.md` does not define an absolute-orientation policy.

**VERIFIED:** no `AbsoluteOrientationSensor` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new AbsoluteOrientationSensor()` call in inline script is not covered by an absolute-orientation prohibition. The existing bans can still fail if those names appear. No claim covers deviceorientation.

## Boundary and threat considerations

The relevant surface is `sensor.quaternion`. A script can read Earth-referenced orientation. The preview's safety argument depends on no sensor data beyond the current page.

Absolute orientation stays outside Slice 1. A future proposal must separately name which orientation data may be read and how the no-telemetry boundary remains in force. Do not treat ordinary events as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1056-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `AbsoluteOrientationSensor`.
- Add an inert fixture that constructs an AbsoluteOrientationSensor without starting it.
- Keep a positive control that the existing event listeners remain allowed.
- State that lexical checks do not cover deviceorientation.

M1056-01 does not authorize checker or test edits, absolute orientation, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `AbsoluteOrientationSensor` absence.
- **INFERRED:** no absolute-orientation-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, orientation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1056-01 remains owner-gated.

**Unit 1056 result:** a distinct `AbsoluteOrientationSensor` boundary is documented. Do not implement M1056-01 without owner approval.
