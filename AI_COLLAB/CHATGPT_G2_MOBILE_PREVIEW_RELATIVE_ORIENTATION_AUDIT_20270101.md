# Unit 1057 — RelativeOrientationSensor boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use RelativeOrientationSensor. `RelativeOrientationSensor` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize relative-orientation access.

`new RelativeOrientationSensor` lets script read orientation relative to a fixed reference. That can collect sensor data after static checks have passed. It is distinct from AbsoluteOrientationSensor and from ordinary events.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `RelativeOrientationSensor` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `RelativeOrientationSensor` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch relative-orientation construction made later.
2. The test module has no RelativeOrientationSensor fixture. Not a test run.
3. The preview script does not construct a `RelativeOrientationSensor`.
4. `SECURITY.md` does not define a relative-orientation policy.

**VERIFIED:** no `RelativeOrientationSensor` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new RelativeOrientationSensor()` call in inline script is not covered by a relative-orientation prohibition. The existing bans can still fail if those names appear. No claim covers AbsoluteOrientationSensor.

## Boundary and threat considerations

The relevant surface is `sensor.quaternion`. A script can read relative orientation. The preview's safety argument depends on no sensor data beyond the current page.

Relative orientation stays outside Slice 1. A future proposal must separately name which orientation data may be read and how the no-telemetry boundary remains in force. Do not treat ordinary events as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1057-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `RelativeOrientationSensor`.
- Add an inert fixture that constructs a RelativeOrientationSensor without starting it.
- Keep a positive control that the existing event listeners remain allowed.
- State that lexical checks do not cover AbsoluteOrientationSensor.

M1057-01 does not authorize checker or test edits, relative orientation, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `RelativeOrientationSensor` absence.
- **INFERRED:** no relative-orientation-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, orientation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1057-01 remains owner-gated.

**Unit 1057 result:** a distinct `RelativeOrientationSensor` boundary is documented. Do not implement M1057-01 without owner approval.
