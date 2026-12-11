# Unit 218 — mobile-preview Screen Wake Lock API audit

**Date:** 2026-12-11  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `8c6a5849d8adc530f9c04e21ff29a004e515a6c2`  
**Scope:** direct Screen Wake Lock API acquisition and sentinel lifecycle. Static source/documentation audit only; no wake lock was requested, no device state was changed, and no browser or hardware interaction occurred.

## Scope and prior-work separation

This unit examines the browser capability to prevent a device screen from dimming, turning off or locking while a page is active. It is distinct from U216 motion/orientation telemetry and U217 Payment Request financial UI. The bounded API surface is:

- `navigator.wakeLock.request("screen")` (including the default screen type);
- `WakeLockSentinel.release()`;
- sentinel state via `released` and `type`;
- release notification via `onrelease` or a `release` event listener.

This does not claim coverage of aliases, computed properties, indirect invocation, HTML event-handler attributes, `Permissions-Policy` headers, iframe `allow="screen-wake-lock"` delegation, the Permissions API query surface, or other system wake-lock types. Those are separate boundaries.

## Exact source pins

All four files were fetched at reviewed HEAD `8c6a5849d8adc530f9c04e21ff29a004e515a6c2` and their blobs match the prior U217 pins:

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | `FORBIDDEN_SCRIPT` and extracted inline-script checks |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 252 statically counted test methods; API-token and fixture search |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | current 224-line intake preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | current security policy |

## Verified repository observations

1. The checker’s `FORBIDDEN_SCRIPT` tuple (lines 17–28) contains no `wakeLock`, `WakeLockSentinel`, or `screen-wake-lock` pattern. The tuple is applied to extracted inline-script text (lines 149–155); no Wake Lock-specific HTML predicate is present.
2. The focused test file contains 252 statically counted `test_*` methods. It has no Screen Wake Lock tokens or wake-lock-specific source-mutation fixture. This is a static count, not a test execution.
3. The 224-line preview has no Screen Wake Lock API, sentinel, or permission-policy token. Its current UI remains intake-only.
4. `SECURITY.md` has no screen wake-lock or display-inactivity policy. Generic execution containment and credential requirements do not explicitly govern this browser capability.
5. The U216 audit explicitly excluded wake lock, and U217 covered a separate Payment Request API boundary; this unit does not duplicate either finding.

## Finding — Screen Wake Lock is outside explicit checker coverage

**VERIFIED:** no dedicated checker predicate or focused test fixture exists for the scoped Screen Wake Lock API; the current preview does not use it.

**INFERRED:** direct inline-script source mutations that request a screen wake lock or use its sentinel lifecycle are not rejected by a Wake Lock-specific checker rule. This does not prove that a target browser exposes the API or grants a request.

The capability is consequential despite platform safeguards:

- MDN describes the API as secure-context-only. Its current reference labels it Baseline 2025, while warning that older devices and browsers may not support it. `navigator.wakeLock.request()` returns a `WakeLockSentinel` when the platform allows the request; requests can fail when the document is hidden/not fully active, policy blocks use, or the platform cannot acquire the lock (for example, low battery).
- The W3C Screen Wake Lock Working Draft dated 24 November 2026 says only visible documents can acquire a screen lock. It permits user agents to deny or automatically release locks due to low battery, power-saving mode, abnormal operation or loss of document visibility/activity. Hidden documents have their active screen locks released.
- The specification notes that a screen wake lock can prevent automatic device locking and accelerate battery depletion; unexpected full depletion can impair calls and network services, including emergency calling. Separately, MDN recommends that applications show interface feedback when a wake lock is active and provide a way for users to disable it; this is application UI guidance, not a W3C requirement for a user-agent notification.
- The current W3C draft states that an explicit permission grant is not required by implementations because screen locks are released when the document becomes hidden. Do not imply that every request triggers a permission prompt. Permissions Policy defaults to `self`; third-party frames require deliberate delegation.

These controls are not a checker guard. This audit does not claim the API defeats OS power management, prevents manual screen-off, or currently runs in PocketCode’s preview.

## M218-01 — bounded regression proposal (owner-gated)

If Slice 1 must remain independent of device power-state changes, consider inert source-only fixtures for:

- `navigator.wakeLock.request("screen")` and the default `request()` form;
- direct sentinel `release()` use;
- sentinel `released` / `type` reads and `onrelease` / `release` event handling.

Assert rejection through source-text analysis only. Keep the unmodified preview and ordinary local UI event handlers as positive controls. Do not call `request()`, acquire/release a lock, alter device sleep settings, query hardware state, or run a browser/device test. Keep patterns specific; do not ban generic occurrences of “wake” or “screen.” Alias/computed/indirect calls and iframe/header policy delegation require separate scope.

**Owner gate:** M218-01 is a proposal only. It does not authorize checker/test edits, device power-state changes, wake-lock acquisition, browser/device validation, deployment-policy changes, or runtime/provider/host/storage/transport/origin selection.

## Evidence and limits

- **VERIFIED:** exact source pins; no scoped guard, fixture or current-preview use; 252 static test-method count; no explicit SECURITY policy.
- **INFERRED:** direct scoped calls are outside Wake Lock-specific checker coverage.
- **UNKNOWN:** target browser/device support, current deployment Permissions Policy, and user-agent/platform wake-lock behavior.
- **NOT RUN:** checker, Python tests, CI, browser, permission query, wake-lock request, sentinel lifecycle, physical device or runtime validation.
- **UNCHANGED:** no source/test/preview/SECURITY/deployment edits; no spend, account, provider workload or external submission.
- **OWNER GATE:** M218-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 218 result:** Screen Wake Lock is a distinct, currently unused browser capability that can suppress automatic screen dimming/locking and consume additional battery; it has no explicit checker/test guard. Next: U219 — refresh the live queue and inspect another genuinely separate, unreviewed boundary.

## Public technical references

- MDN, [Screen Wake Lock API](https://developer.mozilla.org/en-US/docs/Web/API/Screen_Wake_Lock_API) and [WakeLock.request()](https://developer.mozilla.org/en-US/docs/Web/API/WakeLock/request) (accessed 2026-12-11).
- W3C, [Screen Wake Lock API — Working Draft, 24 November 2026](https://www.w3.org/TR/2026/WD-screen-wake-lock-20261124/), especially policy control, request/sentinel lifecycle, automatic release, security and privacy sections (accessed 2026-12-11).
