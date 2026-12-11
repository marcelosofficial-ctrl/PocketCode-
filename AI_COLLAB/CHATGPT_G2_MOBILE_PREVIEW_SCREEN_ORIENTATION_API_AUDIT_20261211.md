# Unit 232 — Screen Orientation API display-control and state audit

**Date:** 2026-12-11  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed starting HEAD:** `005eaf639d7fac51d44b985bec560dc04b71605c`  
**Disposition:** exact-head static source/test inventory plus official API/specification review. No orientation lock, browser interaction, device test or external action.

## Scope and separation

This audit covers direct inline-script use of the Screen Orientation API:
- `screen.orientation.lock()` and `unlock()`, which alter the containing document's orientation lock;
- read-only `screen.orientation.type` and `angle`;
- `ScreenOrientation.change` listeners and the `onchange` handler property.

This is distinct from U216's `DeviceMotionEvent`, `DeviceOrientationEvent` and Generic Sensor telemetry. Those expose physical motion/attitude readings; this unit covers display-orientation state and control. It is also distinct from U231 PushManager/PushSubscription lifecycle and metadata. CSS orientation media queries are not this API. Legacy `window.orientation` / `orientationchange`, aliases, computed properties, indirect invocation, HTML event-handler attributes, and effective embedding/deployment policy are outside this bounded scope.

## Exact source pins

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | 812 lines; finite `FORBIDDEN_SCRIPT` tuple and inline-script scan |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 1,431 lines; 252 statically counted test methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224-line static intake preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | 36-line security requirements |

The four source blobs were fetched from the reviewed branch and match the recorded pins. U216 used the same application/checker source pins; its scope expressly covered sensor telemetry, not Screen Orientation display locking. U231 is a separate Push API subscription audit.

## Verified repository observations

1. The checker defines `FORBIDDEN_SCRIPT` at lines 17–28 and applies those patterns to extracted inline-script text at lines 149–155. It contains no `ScreenOrientation`, `screen.orientation`, orientation lock/unlock or orientation-event predicate.
2. The focused test module contains 252 statically counted `test_*` methods. It contains no Screen Orientation API token or orientation-specific source-mutation fixture.
3. The current preview contains no Screen Orientation API reference. Its event listeners are ordinary local UI interactions.
4. `SECURITY.md` has no Screen Orientation API or display-orientation policy.
5. The U216 sensor audit covers physical motion/orientation telemetry and Generic Sensor readings; it does not establish coverage for `screen.orientation`.

**VERIFIED:** the pinned checker has no dedicated direct Screen Orientation guard; tests have no focused fixture; preview does not use the API; and the security checklist does not explicitly address display-orientation locking/state.

**INFERRED:** a direct inline-script call such as `screen.orientation.lock("landscape")`, or a direct read/listener of `screen.orientation.type`, `angle`, `change` or `onchange`, is outside Screen-Orientation-specific checker coverage. This does not prove every mutation passes every unrelated checker assertion or that a browser will honor a lock.

## Technical and product significance

MDN describes `lock()` as returning a Promise and notes that locking is typically limited to mobile devices and full-screen browser contexts; support is not universal. The API can reject when the document is inactive/hidden, the embedding context forbids orientation lock, the requested orientation is unsupported, or a competing lock operation aborts it. `unlock()` releases the document's orientation lock. The `change` event reports display-orientation changes; `type` and `angle` expose orientation state.

The W3C specification applies visibility and active-document safeguards and privacy mitigations: orientation values are constrained to primary portrait/landscape categories, angle exposure is coarsened, and change-event delivery is restricted. Even with those mitigations, the API changes display behavior and exposes some device/display characteristics. A forced orientation can also interfere with user preference or accessibility needs; the specification calls out users whose devices are mounted in a fixed orientation. Slice 1 has no need for this capability.

These are platform controls, not evidence of a permission prompt or a guaranteed browser restriction in the target deployment. No current device support, effective policy or live state is inferred.

## M232-01 — bounded regression proposal (owner-gated)

If Slice 1 is intended to prohibit programmatic display-orientation control and inspection, consider inert source-only fixtures for:
- direct `screen.orientation.lock(...)` and `unlock()`;
- reads of `screen.orientation.type` and `angle`;
- `screen.orientation.addEventListener("change", ...)` and assignment to `screen.orientation.onchange`;
- positive controls for CSS `@media (orientation: portrait)`, ordinary explanatory text, and local UI event listeners.

Fixtures must remain strings passed to the static checker. Do not call the API, alter device orientation, enter fullscreen, inspect actual device state, or run browser/device tests. Keep patterns narrow; do not reject CSS orientation layout rules or generic UI listeners.

**Owner gate:** M232-01 is a proposal only. It does not authorize checker/test edits or runs, browser/device testing, orientation locking, deployment/embedding policy changes, or runtime/provider/host/storage/transport/origin selection.

## Evidence and limits

- **VERIFIED:** active branch and starting HEAD; exact checker/test/preview/SECURITY blob pins; no direct API-specific checker guard, focused fixture, preview use or explicit security policy; 252 static test-method count.
- **INFERRED:** scoped direct Screen Orientation API use is outside explicit checker coverage.
- **UNKNOWN:** target-browser lock support, actual display state, effective iframe sandbox/Permissions Policy and future product need.
- **NOT RUN:** checker, Python tests, CI, browser, fullscreen, orientation lock/unlock, physical device, runtime, provider or host validation.
- **UNCHANGED:** no checker, test, preview, SECURITY, deployment, runtime, provider, storage, transport, origin or host edits; no spend, account, workload or external submission.
- **OWNER GATE:** M232-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 232 result:** Screen Orientation display lock/state/change observation is absent from the current intake preview but has no dedicated checker/test guard. Next: Unit 233 — refresh the live queue and inspect a distinct, unreviewed boundary.

## Public technical references

- MDN, [ScreenOrientation](https://developer.mozilla.org/en-US/docs/Web/API/ScreenOrientation) — `screen.orientation`, type/angle, methods and change event.
- MDN, [ScreenOrientation.lock()](https://developer.mozilla.org/en-US/docs/Web/API/ScreenOrientation/lock) and [unlock()](https://developer.mozilla.org/en-US/docs/Web/API/ScreenOrientation/unlock) — locking preconditions, support and exceptions.
- W3C, [Screen Orientation specification](https://www.w3.org/TR/screen-orientation/) — safety checks, orientation state, event delivery, privacy and accessibility considerations.
