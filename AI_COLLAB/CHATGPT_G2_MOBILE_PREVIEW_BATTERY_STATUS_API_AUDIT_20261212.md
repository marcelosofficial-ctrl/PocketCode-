# Unit 241 — Battery Status API audit

**Date:** 2026-12-12  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed starting HEAD:** `30572c86353e1bc0f9802493eac0c28e804e4b1a`  
**Disposition:** exact-branch static checker/test/preview/security inventory plus current W3C, MDN and Mozilla primary-source review. No battery API was invoked; no battery state was collected; no browser, device, permission, runtime or external action was performed.

## Scope and prior-work separation

This unit examines the Battery Status API exposed through `Navigator.getBattery()` and the returned `BatteryManager` object:

- `navigator.getBattery()` promise acquisition;
- `charging`, `chargingTime`, `dischargingTime` and `level` read-only values;
- `chargingchange`, `chargingtimechange`, `dischargingtimechange` and `levelchange` events, including the corresponding `on…` handler properties;
- secure-context and Permissions Policy behavior, data minimization, precision and browser-availability limits.

This is distinct from U216's motion/orientation and Generic Sensor APIs. U216 explicitly excluded battery. It is also distinct from U218 Wake Lock, U219 Vibration, U220 Gamepad, U213 Bluetooth/USB/Serial/HID, U212 media capture, U215 NFC and U229 StorageManager metadata. No other device telemetry family is re-audited here.

## Exact source pins and branch reconciliation

The active branch at the start of this unit was `30572c86353e1bc0f9802493eac0c28e804e4b1a`. It is the U240 final continuity/index head. The U240 checkpoint's starting SHA was `52c9df76e88d1fd89883629c4c8d4177d27f5376`; the live branch has the six documented U240 commits after that starting point. The branch was fetched directly before source inspection.

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | 812 lines; `FORBIDDEN_SCRIPT` and inline-script scan |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 1,431 lines; 252 statically counted `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224-line static intake preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | 36-line security requirements |

All four files were fetched from the reviewed branch. Their pins match the recent API audits.

## Verified repository observations

1. The checker's `FORBIDDEN_SCRIPT` tuple (lines 17–28) contains no `getBattery`, `BatteryManager`, `navigator.battery`, battery event or property pattern. The checker extracts inline `<script>` blocks and applies the tuple to their joined source (lines 149–155). The canonical direct `navigator.getBattery()` spelling is therefore not covered by a Battery-specific lexical rule.
2. The focused test module contains 252 statically counted `test_*` methods, but no occurrence of `getBattery`, `BatteryManager`, `chargingchange`, `levelchange`, `chargingTime` or `dischargingTime`. There is no Battery API-specific positive/negative source-mutation fixture. The count is static inventory, not test execution.
3. The 224-line preview contains no Battery API identifier or battery-state read. Its approved intake contract remains local/session-only, metadata-only for selected files, and Run-disabled. Battery-aware scheduling or telemetry is not needed for that contract.
4. `SECURITY.md` covers future execution isolation, outbound-network restriction, resource quotas, authorization, retention, cleanup and data minimization. It contains no explicit Battery Status API or device-power telemetry policy.
5. These findings do not establish that a supported browser exposes the API, that the preview is using it, or that battery information is currently collected. Missing checker coverage is not proof of a runtime vulnerability.

**VERIFIED:** exact source pins; no Battery-specific checker pattern, test fixture, preview use or explicit SECURITY.md policy.  
**INFERRED:** canonical direct calls in scanned inline scripts are not blocked by a Battery-specific lexical rule. Other structural checks may still reject a particular mutation; indirect, computed, aliased and externally supplied object paths are not proven either way.

## API, privacy and compatibility implications

The W3C Battery Status API exposes a promise-returning `Navigator.getBattery()` method and a `BatteryManager` with charging state, charge/discharge timing, a normalized level and change events. The API is exposed on `Window`, not workers. The specification identifies the feature as a policy-controlled capability named `battery`, with a default allowlist of `'self'`; access can reject with `NotAllowedError` when policy denies it. MDN documents secure-context-only access and the same Permissions Policy control.

Battery telemetry is a privacy signal, not merely harmless UI state. W3C explicitly cautions against high-precision readouts because they can create a fingerprinting vector, and allows user agents to require permission or restrict access in private browsing. The specification also permits obfuscation. Importantly, if the user agent cannot report values, the specified defaults emulate a fully charged, plugged-in device. An observed `level === 1` or `charging === true` therefore must not be treated as proof of the device's actual charge/charging state.

MDN currently marks `getBattery()` and Battery Status as **Limited availability / not Baseline**, and states the API is unavailable in Web Workers. Mozilla's Bug 1313580 records removal of Battery API access from web content in Firefox 52. This is a documented browser-specific removal, not a claim that every browser removed the API. No target-browser compatibility test was run.

A naive polling or event-driven implementation can itself add power/CPU work; the W3C introduction warns that naive use can negatively affect battery life. For PocketCode Slice 1, battery telemetry is outside the approved static intake scope and is not needed to meet its requirements. If a later product decision wants power-aware local work, use a clearly optional, privacy-reviewed feature with coarse/rounded state, no cross-session identifier or server reporting, and a safe fallback that assumes battery state is unknown rather than interpreting synthetic defaults as real measurements. This is a design observation, not an implementation recommendation or authorization.

## M241-01 — focused regression proposal (owner-gated)

If the owner confirms that the static intake preview must not read device-power telemetry:

- Add an inert inline-script mutation fixture for `navigator.getBattery()` and assert that the checker rejects it.
- Decide separately whether to reject legacy non-standard `navigator.battery`, `navigator.mozBattery` and `navigator.webkitBattery` access; do not silently expand a standardized API rule to unrelated `navigator` properties.
- Consider whether a fixture is needed for a BatteryManager object supplied by another component. A constructor/acquisition-token fixture alone would not prove that injected `charging`/level properties or change handlers are covered.
- Keep positive controls for ordinary prose containing “battery” and unrelated local UI event listeners such as `click`. Do not reject generic `addEventListener`, all navigator properties or generic event handlers.
- Keep the fixture inert source text only. Do not invoke `getBattery()`, collect readings, inspect device power state, test browser compatibility or infer a real battery state from synthetic defaults.

M241-01 is a proposal only. It does not authorize checker/test edits or runs, a battery-aware feature, telemetry collection, device/browser tests, deployment-policy changes, runtime/provider/host/storage/transport selection, spending or external action.

## Evidence and disposition

- **VERIFIED:** active branch/source pins; no API-specific checker rule or focused fixture; no preview use; no explicit battery policy in SECURITY.md; 252 static test-method count; W3C/MDN/Mozilla primary-source facts reviewed.
- **INFERRED:** direct canonical API calls are outside Battery-specific inline-script lexical coverage; no universal bypass is claimed.
- **UNKNOWN:** target browser/device support, any actual battery API exposure in a wrapper, current permissions policy, and any product requirement for battery-aware behavior.
- **NOT RUN:** checker, Python tests, CI, browser, `getBattery()`, battery readings/events, permission/policy probes, device, runtime, provider or host validation.
- **UNCHANGED:** no checker/test/preview/SECURITY changes or runs; no battery telemetry, endpoint, provider, host, account, workload, deployment, spend, PR or Issue #1 action.
- Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED. M241-01 remains owner-gated.

## Public technical references

- W3C, [Battery Status API — Working Draft, 24 October 2024](https://www.w3.org/TR/battery-status/) — API surface, security/privacy considerations, `getBattery()`, `BatteryManager` defaults and Permissions Policy.
- W3C, [Battery Status API — Editor's Draft](https://w3c.github.io/battery/) — current editor's draft; confirms the `battery` policy-controlled feature and default allowlist.
- MDN, [Navigator.getBattery()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getBattery) and [Battery Status API](https://developer.mozilla.org/en-US/docs/Web/API/Battery_Status_API) — limited availability, secure-context and worker constraints.
- Mozilla Bugzilla, [Bug 1313580 — Remove web content access to Battery API](https://bugzilla.mozilla.org/show_bug.cgi?id=1313580) — Firefox 52 web-content removal record.
