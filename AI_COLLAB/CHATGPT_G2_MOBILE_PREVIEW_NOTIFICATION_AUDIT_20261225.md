# Unit 318 — Notification boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `cf4de77bfce3415f052ae4ed24df018766ef2f77`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Notifications API. `Notification` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize notification display.

`new Notification(...)` or `Notification.requestPermission` lets script request permission and show notifications. That can produce out-of-page UI after static checks have passed. It is distinct from ordinary status text and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `Notification` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `Notification` or `requestPermission` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch notification requests made later.
2. The test module has no Notification fixture. Not a test run.
3. The preview script does not construct or request `Notification`.
4. `SECURITY.md` does not define a notification policy.

**VERIFIED:** no `Notification` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new Notification(...)` or `Notification.requestPermission()` call in inline script is not covered by a notification prohibition. Existing bans can still fail if those names appear in the source text. No claim covers other UI paths.

## Boundary and threat considerations

The relevant surface is the `Notification` constructor and permission request. A script can show system notifications. The preview's safety argument depends on no unexpected out-of-page UI beyond the current page session.

Notifications stay outside Slice 1. A future proposal must separately name which notifications may be shown and how the no-telemetry boundary remains in force. Do not treat status regions as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M318-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `Notification` or `requestPermission`.
- Add an inert fixture that checks for `Notification` without requesting permission.
- Keep a positive control that the existing status-text code remains allowed.
- State that lexical checks do not cover other notification APIs or indirect paths.

M318-01 does not authorize checker or test edits, notifications, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `Notification` absence.
- **INFERRED:** no Notification-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, Notification, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M318-01 remains owner-gated.

**Unit 318 result:** a distinct `Notification` boundary is documented. Do not implement M318-01 without owner approval.
