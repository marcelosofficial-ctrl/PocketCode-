# Unit 752 — wakeLock boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.wakeLock`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize wake-lock access.

`navigator.wakeLock.request(type)` requests a screen or system wake lock. The preview does not request a wake lock.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.wakeLock` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `wakeLock` pattern.
2. The test module has no wakeLock fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `wakeLock` use.
4. `SECURITY.md` does not define a wakeLock policy.

**VERIFIED:** no `wakeLock` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.wakeLock.request(...)` call is not covered by existing bans. No claim covers other power-management APIs as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.wakeLock`. Script can request a wake lock that keeps the screen on. This preview does not request a wake lock. Requesting a wake lock is not permission to keep the device awake or to consume battery.

`navigator.wakeLock` stays outside Slice 1. A future proposal must separately name other power-management APIs. Do not treat ordinary navigator access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M752-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `wakeLock`.
- Add an inert fixture that references `navigator.wakeLock` and does not call `request`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other power-management APIs unless those names are added, and do not cover indirect paths.

M752-01 does not authorize checker or test edits, wake-lock access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `wakeLock` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no wakeLock-specific direct guard. Other power-management APIs were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, wake lock, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M752-01 remains owner-gated.

**Unit 752 result:** a distinct `wakeLock` boundary is documented. Do not implement M752-01 without owner approval.
