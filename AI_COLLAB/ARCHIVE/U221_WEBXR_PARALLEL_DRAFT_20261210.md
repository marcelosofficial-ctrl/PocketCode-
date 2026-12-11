# Archived parallel U221 draft — superseded by the canonical audit

This independently prepared draft is retained for provenance. The canonical U221 report is `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_WEBXR_SESSION_SPATIAL_TRACKING_AUDIT_20261210.md`, indexed in `AI_COLLAB/INDEX.md`. This archive is not a second unit or a separate approval proposal.

---

# Unit 221 — mobile-preview WebXR spatial-tracking/session audit

**Date:** 2026-12-10  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `41f283c6c8aee7381ed7e6a7ed97fd72ee987c72`  
**Scope:** direct core WebXR session discovery/creation and spatial pose/reference-space access. Static repository and official-spec review only; no XR device, session, sensor, camera, controller, or pose data was accessed.

## Scope and separation

U220 explicitly excluded WebXR controller input/haptics. U219 separately excluded WebXR haptics; U216 covered device-motion/orientation and Generic Sensor APIs, not XR's session-bound spatial model. This unit is limited to the core WebXR Device API.

Direct surface reviewed:
- `navigator.xr.isSessionSupported(mode)` and `navigator.xr.requestSession(mode, options)`;
- `XRSession.requestReferenceSpace(type)`;
- frame pose access via `XRFrame.getViewerPose(referenceSpace)` and `XRFrame.getPose(space, baseSpace)`;
- resulting `XRViewerPose`, `XRPose`, `XRReferenceSpace` and the `local`, `local-floor`, `bounded-floor`, and `unbounded` reference-space classes;
- session-bound frame callbacks as the mechanism by which pose data may be repeatedly observed.

Out of scope: WebXR Gamepads Module and actuator output (U220 explicitly excluded WebXR controller input); WebXR hit-test, anchors, depth sensing, hand tracking, DOM Overlay, camera access and other optional modules; WebGL/WebGPU rendering generally; aliases/computed/indirect calls; headers, iframe policy configuration and actual deployment behavior.

## Exact source pins

All four files were fetched from the active branch, which compares identical to reviewed HEAD `41f283c6c8aee7381ed7e6a7ed97fd72ee987c72`.

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | `FORBIDDEN_SCRIPT` lines 17–28; inline-script extraction/scan lines 149–155 |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 252 statically counted `test_*` methods; WebXR token/fixture scan |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224-line current intake preview; WebXR token scan |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | browser capability/security policy |

## Verified repository observations

1. The checker's forbidden-script tuple contains no `navigator.xr`, `requestSession`, XR pose/reference-space, or other WebXR predicate. The tuple is applied to extracted inline-script text.
2. The focused test file has 252 statically counted `test_*` methods, but contains no `WebXR`, `navigator.xr`, `requestSession`, `XRSession`, `XRViewerPose`, `XRPose`, or `XRReferenceSpace` token and no WebXR-specific mutation fixture. This is a static count, not a test execution.
3. The 224-line preview contains none of those scoped WebXR tokens. Its present behavior remains the bounded, non-executing intake workflow.
4. `SECURITY.md` has no XR/spatial-tracking/session policy. Its general requirements for an eventual execution host do not establish a browser-preview WebXR guard.
5. U220 explicitly excludes WebXR controller input/haptics; U219 explicitly excludes WebXR haptics. This unit does not re-audit Gamepad or device-motion APIs.

## Finding — direct WebXR spatial access is outside explicit checker coverage

**VERIFIED:** no dedicated core WebXR predicate or focused fixture exists in the pinned checker/tests; the pinned preview does not use the scoped API.

**INFERRED:** direct inline-script source mutations that discover XR support, request a session, create spatial reference spaces, or read XR poses are not rejected by a WebXR-specific checker predicate. This is a static source-coverage finding, not proof that any target browser exposes WebXR or that a device will grant a session.

The current W3C WebXR Candidate Recommendation Draft (4 December 2026) describes WebXR as access to VR/AR devices, including sensors and head-mounted displays. Its security model is significant:
- Creating an immersive session can engage XR sensors, take over the device display, interrupt another application's XR access, and incur power/performance cost. Immersive requests require transient activation or an explicitly launched web app plus understood user intent.
- Sensor-derived `XRPose` and `XRViewerPose` values are sensitive and can support input sniffing, gaze tracking or fingerprinting. Pose reporting is constrained by session visibility, user intent and UA privacy adjustments.
- Reference spaces can reveal movement patterns, height, device/user profiles and, for `unbounded`, potentially specific geographic location. These protections do not make the data non-sensitive.
- The `xr-spatial-tracking` Permissions Policy controls spatial sessions; its default allowlist is `self`. Blocking it prevents immersive sessions, while inline sessions are limited to viewer-only space. This is a policy control, not evidence that PocketCode's deployed origin currently sets a restrictive header.
- `isSessionSupported()` is a capability/disclosure signal, not a guarantee a later session will succeed; the specification deliberately allows privacy-preserving ambiguity.

MDN also documents user-event/user-intent and active/focused trustworthy-document requirements for immersive and feature-bearing inline requests. WebXR and the relevant Permissions Policy directive have limited/experimental browser availability; support must not be assumed.

## M221-01 — bounded regression proposal (owner-gated)

If Slice 1 must remain free of XR session/spatial capabilities, consider inert source-only fixtures for:
- `navigator.xr.isSessionSupported(...)` and `navigator.xr.requestSession(...)`;
- `XRSession.requestReferenceSpace(...)`;
- `XRFrame.getViewerPose(...)` and `XRFrame.getPose(...)`;
- direct `navigator.xr` capability access and `devicechange` listener registration, if included in the intended boundary.

Assert rejection through source-text analysis only. Preserve ordinary local UI handlers and the unmodified preview as positive controls. Do not initialize XR, enumerate devices, request permissions, create sessions, read pose/input data, invoke optional XR modules, or run browser/device tests. Keep patterns specific; do not ban generic occurrences of “XR” in explanatory text. Alias/computed/indirect forms and optional modules remain separate scopes.

**Owner gate:** M221-01 is a proposal only. It does not authorize checker/test edits, XR session/device/pose access, browser/device validation, permissions or deployment-policy changes, optional XR modules, native integration, or runtime/provider/host/storage/transport/origin selection.

## Evidence and limits

- **VERIFIED:** active branch equals reviewed HEAD; exact source pins; no direct WebXR guard, focused fixture or current-preview use; 252 static test-method count; U219/U220 exclusions.
- **INFERRED:** direct scoped WebXR source use is outside WebXR-specific checker coverage.
- **UNKNOWN:** target browser/device support, deployed Permissions Policy, available XR hardware, session permission behavior and actual sensor exposure.
- **NOT RUN:** checker, Python tests, CI, browser, XR device enumeration, session creation, pose/reference-space reads, camera/hand/depth/hit-test modules or physical-device validation.
- **UNCHANGED:** no source/test/preview/SECURITY/deployment edits; no spend, account, provider workload or external submission.
- **OWNER GATE:** M221-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 221 result:** core WebXR session/spatial-tracking access is a distinct, currently unused browser capability with no explicit checker/test guard. Next: U222 — refresh the live queue and inspect another genuinely separate, unreviewed boundary.

## Public technical references

- W3C, [WebXR Device API — Candidate Recommendation Draft, 4 December 2026](https://www.w3.org/TR/2026/CRD-webxr-20261204/) and [latest published version](https://www.w3.org/TR/webxr/) (session lifecycle, privacy, poses, reference spaces and Permissions Policy; accessed 2026-12-10).
- MDN, [WebXR permissions and security](https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API/Permissions_and_security) and [Permissions-Policy: xr-spatial-tracking](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/xr-spatial-tracking) (user intent, trustworthy active document and policy behavior; accessed 2026-12-10).
