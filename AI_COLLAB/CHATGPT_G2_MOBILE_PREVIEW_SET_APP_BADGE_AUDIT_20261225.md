# Unit 621 — navigator.setAppBadge boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `navigator.setAppBadge`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize an app badge.

`navigator.setAppBadge(contents)` puts a badge on the installed app icon. `navigator.clearAppBadge` was not this method. A Notification file already exists and is not this method. The preview does not set a badge.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`setAppBadge` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `setAppBadge` pattern.
2. The test module has no setAppBadge fixture. Not a test run.
3. The preview does not call `navigator.setAppBadge`.
4. `SECURITY.md` does not define an app-badge policy.

**VERIFIED:** no `setAppBadge` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `navigator.setAppBadge` call is not covered by a Notification audit that does not spell this name. No claim covers `clearAppBadge` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `setAppBadge`. A number or a flag can leave the page and sit on the home screen. That can reveal that the draft changed, or how many items are waiting, without the user opening the page. This preview does not badge the icon. An app badge is not permission to write outside the page.

`navigator.setAppBadge` stays outside Slice 1. A future proposal must separately name `clearAppBadge`. Do not treat a Notification audit as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M621-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `setAppBadge`.
- Add an inert fixture that calls `navigator.setAppBadge` and does not call `clearAppBadge` or `Notification`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `clearAppBadge` unless that name is added, and do not cover indirect paths.

M621-01 does not authorize checker or test edits, badges, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `setAppBadge` absence.
- **INFERRED:** no setAppBadge-specific direct guard. `clearAppBadge` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, badges, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M621-01 remains owner-gated.

**Unit 621 result:** a distinct `navigator.setAppBadge` boundary is documented. Do not implement M621-01 without owner approval.
