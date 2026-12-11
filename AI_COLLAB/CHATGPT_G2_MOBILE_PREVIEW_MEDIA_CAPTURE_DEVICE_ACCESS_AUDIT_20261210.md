# Unit 212 — mobile-preview media capture and device enumeration audit

**Date:** 2026-12-10  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed branch HEAD:** `ebc20a30c73b4c8e446f7a1693464338a4a8f6b3`  
**Disposition:** exact-head static source/test and official-reference review only. No checker/test edits, API invocation, permission prompt, capture, recording, browser/device validation or external action.

## Scope and prior-work separation

This audit checks browser access to camera/microphone input, user-selected screen capture and media-device metadata. It is a local privacy/capability boundary: it can expose audiovisual input or details about attached devices to page script after the relevant browser/user controls. It is distinct from U211 inbound cross-context messaging, U210 geolocation, U209 clipboard writes and U196 outbound cross-context messaging, network/navigation egress and prior persistence/resource audits.

Included API surfaces:
- `navigator.mediaDevices.getUserMedia()` — camera/microphone (or other supported media input) stream acquisition.
- `navigator.mediaDevices.getDisplayMedia()` — user-selected screen/window/tab capture.
- `navigator.mediaDevices.enumerateDevices()` — media input/output device inventory and metadata.
- `navigator.mediaDevices.selectAudioOutput()` — user-mediated audio-output device selection.
- Legacy `navigator.getUserMedia()` — deprecated callback-based input capture surface.

`MediaRecorder` and `captureStream()` are not treated as acquisition APIs here; they operate on an existing stream or media element and are outside this bounded pass.

## Exact source pins

| File | Blob SHA |
|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` |

The branch ref was compared with the prior checkpoint and was identical at `1d9e466`. The four source pins match the adjacent exact-head audits. The focused test file has 252 uniquely named `test_*` methods (static count, not a test run).

## Verified source observations

1. The checker scans extracted inline script text against `FORBIDDEN_SCRIPT`, but that tuple contains no media-capture or media-device-enumeration pattern. It does not explicitly reject any of the API surfaces listed above.
2. The focused 252-method test suite contains no references or mutation fixtures for these APIs.
3. The current preview contains no `navigator.mediaDevices`, `getUserMedia`, `getDisplayMedia`, `enumerateDevices`, `selectAudioOutput`, `MediaRecorder` or legacy `navigator.getUserMedia` reference.
4. `SECURITY.md` covers future execution isolation, outbound networking and collection minimization, but does not define a media-capture prohibition or explicit no-camera/no-microphone/no-screen-capture policy for the intake preview.

## Finding — media capture and device enumeration are outside explicit checker coverage

**VERIFIED:** no media API guard or regression fixture exists in the inspected checker/tests; the current preview does not use these APIs.

**INFERRED:** a future or injected inline-script mutation calling these APIs is not rejected by a media-specific checker rule. MDN documents that `getUserMedia()` requests user permission and returns a MediaStream; it is restricted to secure contexts and browser permission/policy controls. `getDisplayMedia()` prompts the user to select a display surface and grant capture permission. `enumerateDevices()` returns device information, with access/visibility constrained by secure-context, visibility, permission and Permissions Policy rules. The legacy `Navigator.getUserMedia()` is deprecated but documented as a separate callback-based method.

These browser controls are meaningful safeguards; this audit does not imply silent permission bypass. However, they are not equivalent to a product-level rule that a simple task-intake preview must not request camera, microphone, screen or device access. The preview has no current need for those capabilities.

Official references:
- MDN, [MediaDevices.getUserMedia()](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getUserMedia)
- MDN, [MediaDevices.getDisplayMedia()](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia)
- MDN, [MediaDevices.enumerateDevices()](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/enumerateDevices)
- MDN, [MediaDevices interface and selectAudioOutput()](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices)
- MDN, [deprecated Navigator.getUserMedia()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getUserMedia)

## M212-01 — bounded regression proposal (owner-gated)

If the intake-preview contract is to remain media-device independent, consider source-only mutation fixtures for:
- `navigator.mediaDevices.getUserMedia({audio:true, video:true})`;
- `navigator.mediaDevices.getDisplayMedia({video:true})`;
- `navigator.mediaDevices.enumerateDevices()`;
- `navigator.mediaDevices.selectAudioOutput()`;
- legacy `navigator.getUserMedia(...)`;
- the unmodified preview as a positive control.

The checker should reject these source mutations without invoking an API, opening a browser chooser, prompting for permission, capturing data or inspecting devices. Keep patterns narrow and document that static regex checks are not a complete JavaScript capability sandbox; alias/computed/indirect forms need separate explicit coverage if authorized. Do not add a broad `MediaStream` ban that could reject harmless explanatory text or unrelated code without a defined policy.

**Owner gate:** M212-01 is a proposal only. It does not authorize checker/test edits, browser/device tests, permission requests, camera/microphone/screen use, or any runtime/provider/host/storage/transport/origin decision.

## Evidence and limits

- **VERIFIED:** exact source pins and branch ref; 252 unique test methods; no listed media API tokens in checker, tests, preview or SECURITY; checker has no media-specific forbidden pattern; current preview does not request media/device access.
- **INFERRED:** listed API mutations are outside explicit media-specific checker coverage; browser permissions and secure-context/policy controls still apply.
- **NOT RUN:** checker, Python tests, CI, browser, permission prompts, media capture, device enumeration, recording, network observation, accessibility, device, runtime, provider or host validation.
- **UNCHANGED:** no source/test/preview/SECURITY/deployment edits; no owner decision, G2 implementation, spend, account, provider workload or external submission.
- **GATE:** M211-01 remains owner-gated; G2 implementation unauthorized. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 212 result:** documented a distinct audiovisual/device-metadata privacy boundary without implying current capture or permission bypass. Next: Unit 213 — refresh the live queue and select another unreviewed boundary.
