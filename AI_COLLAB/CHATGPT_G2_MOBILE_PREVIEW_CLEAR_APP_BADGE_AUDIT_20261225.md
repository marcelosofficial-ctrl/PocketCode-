# Unit 625 — navigator.clearAppBadge boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `navigator.clearAppBadge`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize clearing an app badge.

`navigator.clearAppBadge()` removes the badge from the installed app icon. U621 covered `navigator.setAppBadge`, which sets one. This method clears it. The preview does not clear a badge.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`clearAppBadge` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `clearAppBadge` pattern.
2. The test module has no clearAppBadge fixture. Not a test run.
3. The preview does not call `navigator.clearAppBadge`.
4. `SECURITY.md` does not define a badge-clear policy.

**VERIFIED:** no `clearAppBadge` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `navigator.clearAppBadge()` call is not covered by U621. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `clearAppBadge`. Clearing a badge is still a write outside the page. It can hide a count the user was using as a signal. This preview does not touch the icon. Clearing a badge is not permission to change the home screen.

`navigator.clearAppBadge` stays outside Slice 1. A future proposal must keep it separate from `setAppBadge`. Do not treat U621 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M625-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `clearAppBadge`.
- Add an inert fixture that calls `navigator.clearAppBadge` and does not call `navigator.setAppBadge`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M625-01 does not authorize checker or test edits, badges, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `clearAppBadge` absence.
- **INFERRED:** no clearAppBadge-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, badges, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M625-01 remains owner-gated.

**Unit 625 result:** a distinct `navigator.clearAppBadge` boundary is documented. Do not implement M625-01 without owner approval.
