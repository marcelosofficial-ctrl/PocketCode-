# Unit 696 — screen.orientation.unlock boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `screen.orientation.unlock`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize an orientation unlock.

`screen.orientation.unlock()` releases a lock from `orientation.lock`. U687 covered the lock. This method is the unlock. The preview does not unlock orientation.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`orientation.unlock` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `orientation.unlock` pattern.
2. The test module has no orientation.unlock fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `screen.orientation.unlock` call.
4. `SECURITY.md` does not define an orientation-unlock policy.

**VERIFIED:** no `orientation.unlock` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `screen.orientation.unlock` call is not covered by U687. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `screen.orientation.unlock`. A later script can release a lock the page had set, changing how the draft is shown. This preview does not lock or unlock the screen. An unlock is not permission to change rotation.

`screen.orientation.unlock` stays outside Slice 1. A future proposal must keep it separate from `orientation.lock`. Do not treat U687 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M696-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `orientation.unlock`.
- Add an inert fixture that calls `screen.orientation.unlock` and does not call `screen.orientation.lock`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M696-01 does not authorize checker or test edits, orientation changes, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `orientation.unlock` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no orientation.unlock-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, orientation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M696-01 remains owner-gated.

**Unit 696 result:** a distinct `screen.orientation.unlock` boundary is documented. Do not implement M696-01 without owner approval.
