# Unit 568 — navigator.maxTouchPoints boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `navigator.maxTouchPoints`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a touch-point count.

`navigator.maxTouchPoints` is how many touch points the device reports. It is a number, not a touch event. U467 covered `getCoalescedEvents`. U523 covered `getPredictedEvents`. This property is the capability count. The preview does not read it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.maxTouchPoints` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `maxTouchPoints` pattern.
2. The test module has no maxTouchPoints fixture. Not a test run.
3. The preview does not read `navigator.maxTouchPoints`.
4. `SECURITY.md` does not define a touch-capability policy.

**VERIFIED:** no `maxTouchPoints` guard, fixture, preview read, or SECURITY policy was found.

**INFERRED:** a future `navigator.maxTouchPoints` read is not covered by U467 or U523. No claim covers a `touchstart` listener, which was not this property, or indirect paths.

## Boundary and threat considerations

The relevant surface is `maxTouchPoints`. Zero often means a desktop. A positive number often means a touch screen. The page can then change its layout or its offer. The number is also a fingerprint bit. This preview does not ask. A touch-point count is not permission to detect the device.

`navigator.maxTouchPoints` stays outside Slice 1. A future proposal must separately name touch event listeners. Do not treat U523 as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M568-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `maxTouchPoints`.
- Add an inert fixture that reads `navigator.maxTouchPoints` and does not call `getPredictedEvents`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover touch event names unless those names are added, and do not cover indirect paths.

M568-01 does not authorize checker or test edits, touch detection, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `maxTouchPoints` absence.
- **INFERRED:** no maxTouchPoints-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, touch, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M568-01 remains owner-gated.

**Unit 568 result:** a distinct `navigator.maxTouchPoints` boundary is documented. Do not implement M568-01 without owner approval.
