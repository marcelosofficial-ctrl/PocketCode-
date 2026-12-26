# Unit 644 — transferControlToOffscreen boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `transferControlToOffscreen`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize transferring a canvas.

`canvas.transferControlToOffscreen()` detaches a visible canvas and returns an `OffscreenCanvas`. An `OffscreenCanvas` file already exists and is not this method. The preview does not transfer a canvas.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`transferControlToOffscreen` was re-scanned across those bytes on 2026-12-26. U635, U636, U638, U639, U641, and U642 were not issued.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `transferControlToOffscreen` pattern.
2. The test module has no transferControlToOffscreen fixture. Not a test run.
3. The preview does not call `transferControlToOffscreen`.
4. `SECURITY.md` does not define a canvas-transfer policy.

**VERIFIED:** no `transferControlToOffscreen` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `transferControlToOffscreen()` call is not covered by an `OffscreenCanvas` audit that does not spell this name. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `transferControlToOffscreen`. The canvas can be moved to a worker, so drawing continues where the user cannot see the script. This preview has no canvas to transfer. A transfer is not permission to move drawing off the page.

`transferControlToOffscreen` stays outside Slice 1. A future proposal must keep it separate from `new OffscreenCanvas`. Do not treat that older file as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M644-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `transferControlToOffscreen`.
- Add an inert fixture that calls `transferControlToOffscreen` and does not construct an `OffscreenCanvas` by that name alone.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M644-01 does not authorize checker or test edits, canvas transfer, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `transferControlToOffscreen` absence.
- **INFERRED:** no transferControlToOffscreen-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, canvas, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M644-01 remains owner-gated.

**Unit 644 result:** a distinct `transferControlToOffscreen` boundary is documented. Do not implement M644-01 without owner approval.
