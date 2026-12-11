# Unit 214 — mobile-preview Notifications API audit

**Date:** 2026-12-11  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `8aa9715eafe5601c8dddb91c9afa3da5c00811d5`  
**Scope:** direct, non-persistent Notifications API permission and display surfaces only. Static source/documentation audit; no permission prompt or notification was requested or shown.

## Scope boundary

Reviewed:
- `Notification.permission` (current origin's notification permission state);
- `Notification.requestPermission()` (requests origin permission);
- `new Notification(title, options)` (non-persistent system notification in supporting browsers).

Not reviewed here: service-worker persistent notifications (`ServiceWorkerRegistration.showNotification()`), Push API subscription/receiving, notification click navigation, permission-query APIs, or alias/computed invocation forms. The checker already contains a `serviceWorker` forbidden-script token, but this audit does not claim it comprehensively blocks every service-worker access form. Those are separate surfaces.

## Exact source pins

| File | Blob SHA |
|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` |

Focused test file: 252 statically counted `test_*` methods; this is not a test execution.

## Verified source observations

1. The checker's `FORBIDDEN_SCRIPT` tuple at lines 17–28 contains no Notifications API, `Notification.permission`, `Notification.requestPermission()` or `new Notification()` pattern. The tuple is applied to extracted inline script text at lines 149–155.
2. The focused tests contain no Notifications API references or notification-specific mutation fixtures.
3. The current preview contains no Notifications API references and no notification permission/display control.
4. `SECURITY.md` has no notification-permission or OS-notification display policy.
5. The checker does include a `serviceWorker` token, relevant to persistent notifications, but that is not a substitute for a direct Notifications API rule and is not assessed as an exhaustive service-worker boundary here.

## Finding — direct notification permission/display is outside explicit checker coverage

**VERIFIED:** no direct Notifications API guard or focused test exists in the pinned checker/tests; the pinned preview does not use it.

**INFERRED:** direct source mutations using `Notification.requestPermission()` and `new Notification(...)` are not rejected by a notification-specific checker predicate. This is not a claim that every browser permits the call or that permission can be silently granted.

MDN documents that the API is secure-context-only in supporting browsers; the current origin must be granted permission to display system notifications. `requestPermission()` returns `granted`, `denied` or `default` and should be invoked in response to a user gesture. On supported desktop contexts, non-persistent notifications are rendered by the operating system and can appear outside the page viewport, including after switching tabs/apps. The constructor throws in nearly all mobile browsers; MDN says mobile sites need persistent service-worker notifications instead. Therefore, the direct constructor path has limited mobile usefulness, but permission prompting and desktop OS-notification behavior remain distinct browser side effects.

This audit does not claim a permission bypass, background execution, or push delivery. Browser permission prompts and platform support are material controls.

Official references:
- MDN, [Notifications API](https://developer.mozilla.org/en-US/docs/Web/API/Notifications_API): secure context, OS-rendered display, persistent/non-persistent distinction and user permission/gesture.
- MDN, [Notification.requestPermission()](https://developer.mozilla.org/en-US/docs/Web/API/Notification/requestPermission_static): origin-scoped permission result and secure-context requirement.
- MDN, [Notification() constructor](https://developer.mozilla.org/en-US/docs/Web/API/Notification/Notification): title/body/data behavior and mobile support limitation.

## M214-01 — bounded regression proposal (owner-gated)

If Slice 1 is intended to have no system-notification side effects, consider inert source-only mutation fixtures for:
- `Notification.permission`;
- `Notification.requestPermission()`;
- `new Notification("test")`.

Assert rejection by checker text analysis only, with the unmodified preview and ordinary local DOM event handlers as positive controls. Do not instantiate a Notification, request permission, trigger an OS prompt, or display a system notification. Keep the patterns narrow; do not reject arbitrary strings/comments containing the word "notification". Computed/aliased references and persistent service-worker notification paths are explicitly outside this proposal.

**Owner gate:** M214-01 is a proposal only. It does not authorize checker/test edits, browser tests, permission prompts, notifications, service-worker/Push implementation, or runtime/provider/host/storage/transport selection.

## Evidence and limits

- **VERIFIED:** exact branch/source pins; no direct Notifications API guard, fixture or current-preview use; 252 static test-method count; SECURITY scope.
- **INFERRED:** direct API source mutations are outside a notification-specific checker rule; actual display depends on browser support and origin permission.
- **UNKNOWN:** browser support, current origin permission, OS notification settings and deployment context.
- **NOT RUN:** checker, Python tests, CI, browser, permission request, notification display, service-worker/push, device, runtime, provider or host validation.
- **UNCHANGED:** no source/test/preview/SECURITY/deployment edits; no spend, account, provider workload or external submission.
- **OWNER GATE:** M214-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 214 result:** a distinct direct system-notification capability boundary is documented. Next: Unit 215 — refresh live HEAD and inspect a genuinely separate boundary.
