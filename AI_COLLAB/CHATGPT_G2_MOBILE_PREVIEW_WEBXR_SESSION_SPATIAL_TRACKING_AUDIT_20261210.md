# Unit 221 — mobile-preview WebXR session and spatial-tracking API audit

**Date:** 2026-12-10  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `41f283c6c8aee7381ed7e6a7ed97fd72ee987c72`  
**Scope:** direct WebXR Device API entry/session creation and spatial-pose/reference-space access. Static source/test review and public-spec research only; no XR device, session, sensor, pose, or display was accessed.

## Scope and separation

U220 explicitly left WebXR controller input/haptics outside its Gamepad scope. This audit covers the distinct WebXR session and spatial-tracking boundary, not controller/Gamepad input. It is limited to direct WebXR Device API use:

- `navigator.xr`, `XRSystem.isSessionSupported()` and `XRSystem.requestSession()`;
- `XRSession.requestReferenceSpace()`, session frame callbacks and `XRFrame.getViewerPose()` / `getPose()`;
- spatial reference-space exposure, including `local`, `local-floor`, `bounded-floor` and `unbounded`;
- direct XR device-availability change handling.

Out of scope: aliases, computed/indirect invocation, WebXR input sources/controllers, legacy/non-standard APIs, WebXR AR hit-test/anchors/plane/mesh/depth modules, WebGL context conversion, native APIs, camera APIs already audited separately, and deployed response-header/iframe policy configuration. No claim is made about these neighboring boundaries.

## Exact source pins

The following files were fetched from the active branch after resolving its current tip to `41f283c6c8aee7381ed7e6a7ed97fd72ee987c72`. The source blobs are unchanged from the immediately preceding U220 review:

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | `FORBIDDEN_SCRIPT` and inline-script scan |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 252 statically counted test methods; full-file token scan |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224-line intake preview; full-file token scan |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | current safety requirements |

## Verified repository observations

1. The checker's `FORBIDDEN_SCRIPT` tuple has no `navigator.xr`, `XRSystem`, `requestSession`, `XRSession`, pose, or spatial-tracking predicate. It checks extracted inline-script text against its explicit forbidden-pattern list.
2. A full-file scan of the 1,431-line focused test module found no `navigator.xr`, `XRSession`, `XRSystem`, `xr-spatial-tracking`, `requestSession`, `isSessionSupported`, `requestReferenceSpace`, `XRFrame`, or `XRInputSource` token. The 252 `test_*` method count is static inspection, not test execution.
3. The 224-line preview contains none of those scoped API tokens. Its existing behavior remains static task intake; it does not initialize XR or create a session.
4. `SECURITY.md` has no WebXR, spatial-tracking, pose-data, immersive-session, or XR Permissions Policy guidance.
5. U220's Gamepad audit expressly excluded WebXR controller input/haptics, so this is a distinct adjacent boundary rather than a repeat.

## Finding — direct WebXR session/spatial tracking is outside explicit checker coverage

**VERIFIED:** no dedicated WebXR predicate or focused regression fixture exists in the pinned checker/tests; the pinned preview does not use the scoped API; the security checklist does not name this capability.

**INFERRED:** a direct inline-script source mutation that initializes `navigator.xr`, queries support, requests an XR session, obtains spatial reference spaces, or reads poses is not rejected by a WebXR-specific checker predicate. This is a static coverage finding, not proof that a particular browser exposes XR hardware or that an immersive session can start.

The W3C WebXR Device API Candidate Recommendation Draft (4 December 2026) identifies WebXR as an interface to VR/AR devices, sensors and head-mounted displays. Its application flow queries support, then calls `requestSession()` in a transient user-activation event. Immersive sessions engage device sensors, take over display access and present immersive content; the specification requires a meaningful user-intent signal. `navigator.xr` and `XRSystem` are secure-context APIs.

The specification's `xr-spatial-tracking` Permissions Policy feature has a default allowlist of `self`. Blocking it prevents immersive sessions and limits inline sessions to the `viewer` reference space. This is a browser policy control, not a checker rule; the actual policy applied to any deployed preview is UNKNOWN.

Pose data is expressly treated as sensitive: the specification describes risks including input sniffing, gaze tracking and fingerprinting. Depending on reference-space type, spatial data may also enable gait analysis, profiling or inference of a user's geographic location. User consent and reference-space feature requirements constrain exposure, but these platform mitigations do not establish that PocketCode's static checker rejects XR access.

The W3C document is a Candidate Recommendation Draft and explicitly remains a work in progress; its requirements should not be represented as proof of uniform browser implementation. MDN also describes the `xr-spatial-tracking` Permissions Policy directive as limited availability / not Baseline.

## M221-01 — bounded regression proposal (owner-gated)

If Slice 1 must remain independent of immersive-device and spatial-tracking access, consider inert source-only mutation fixtures for:

- `navigator.xr.isSessionSupported(...)` and `navigator.xr.requestSession(...)`;
- `XRSession.requestReferenceSpace(...)`;
- `XRFrame.getViewerPose(...)` and `getPose(...)`;
- direct `xr-spatial-tracking` / XR device-availability event handling where the checker scans inline script.

Assert rejection through source-text analysis only. Keep the unmodified preview and ordinary local UI handlers as positive controls. Do not connect or enumerate XR hardware, request a session, collect pose/location data, launch immersive content, alter deployment headers, or run browser/device tests. Keep patterns API-specific; do not reject generic text such as “XR” in prose.

**Owner gate:** M221-01 is a proposal only. It does not authorize checker/test edits, XR session/device access, sensor/pose collection, WebGL changes, policy/deployment changes, native integrations, or runtime/provider/host/storage/transport/origin selection.

## Evidence and limits

- **VERIFIED:** branch tip and exact source blob pins; no scoped WebXR checker guard, test fixture, preview use, or SECURITY policy text.
- **INFERRED:** direct scoped WebXR API use is outside WebXR-specific checker coverage.
- **UNKNOWN:** browser/device support, deployed Permissions Policy and iframe policy, user-consent state, and whether any actual runtime can create an XR session.
- **NOT RUN:** checker, Python tests, CI, browser, XR capability query, device enumeration, session creation, pose reads, sensor access, immersive presentation, physical-device or runtime validation.
- **UNCHANGED:** no source/test/preview/SECURITY/deployment edits; no spend, account, provider workload or external submission.
- **OWNER GATE:** M221-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 221 result:** direct WebXR session and spatial-tracking access is a distinct, unused browser capability with no explicit checker/test guard. Next: U222 — refresh live queue and inspect another genuinely separate, unreviewed boundary.

## Public technical references

- W3C, [WebXR Device API — Candidate Recommendation Draft, 4 December 2026](https://www.w3.org/TR/2026/CRD-webxr-20261204/) (secure-context entry point, session flow, poses/reference spaces, sensitive information and Permissions Policy).
- MDN, [WebXR permissions and security](https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API/Permissions_and_security) and [Permissions-Policy: xr-spatial-tracking](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/xr-spatial-tracking) (user intent and support caveats).
