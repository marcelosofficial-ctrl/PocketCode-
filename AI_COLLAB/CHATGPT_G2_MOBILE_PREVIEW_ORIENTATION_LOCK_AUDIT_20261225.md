# Unit 687 — screen.orientation.lock boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `screen.orientation.lock`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize an orientation lock.

`screen.orientation.lock(orientation)` forces portrait or landscape. Reading `screen.orientation.type` was not this method. The preview does not lock orientation.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`orientation.lock` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `orientation.lock` pattern.
2. The test module has no orientation.lock fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `screen.orientation.lock` call.
4. `SECURITY.md` does not define an orientation-lock policy.

**VERIFIED:** no `orientation.lock` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `screen.orientation.lock` call is not covered by a type read that does not exist in these bytes. No claim covers `orientation.unlock` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `screen.orientation.lock`. The page can stop the phone from rotating. That changes how the user sees the draft. This preview does not lock the screen. An orientation lock is not permission to force a rotation.

`screen.orientation.lock` stays outside Slice 1. A future proposal must separately name `orientation.unlock`. Do not treat a CSS orientation media query as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M687-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `orientation.lock`.
- Add an inert fixture that calls `screen.orientation.lock` and does not call `orientation.unlock`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `orientation.unlock` unless that name is added, and do not cover indirect paths.

M687-01 does not authorize checker or test edits, orientation locks, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `orientation.lock` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no orientation.lock-specific direct guard. `orientation.unlock` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, orientation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M687-01 remains owner-gated.

**Unit 687 result:** a distinct `screen.orientation.lock` boundary is documented. Do not implement M687-01 without owner approval.
