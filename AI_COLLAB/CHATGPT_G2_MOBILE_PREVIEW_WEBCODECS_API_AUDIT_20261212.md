# Unit 240 — WebCodecs API audit

**Date:** 2026-12-12  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**Reviewed starting HEAD:** `52c9df76e88d1fd89883629c4c8d4177d27f5376`  
**Disposition:** source-pinned static checker/test/preview/security inventory plus current W3C, MDN and Chrome technical-documentation review. No codec was instantiated; no media was decoded/encoded; no file, stream, camera, microphone, worker, browser or device operation was performed.

## Scope and separation

This audit covers the browser WebCodecs API: `VideoEncoder`, `VideoDecoder`, `AudioEncoder`, `AudioDecoder`, and `ImageDecoder`; raw media objects (`VideoFrame`, `AudioData`); encoded chunks (`EncodedVideoChunk`, `EncodedAudioChunk`); codec configuration/support probing; asynchronous encode/decode queues; output/error callbacks; `encodeQueueSize`/`decodeQueueSize`; `configure()`, `encode()`, `decode()`, `flush()`, `reset()`, `close()`; and frame/data cloning, transfer and release.

This is a distinct boundary from U223 Web Audio graph/output, U224 HTML media-element playback, U212 media capture/device access, U222 WebGPU, U236 WebRTC, U237 EventSource, U238 WebTransport and U239 WebSocket. Those APIs may supply or consume media, but WebCodecs exposes low-level codec processing and media-frame/chunk objects directly. This audit does not re-audit those APIs, media container demux/mux libraries, generic workers, aliases/computed invocation, or all ways to obtain an API object.

## Exact source pins and branch reconciliation

The U239 final checkpoint is `52c9df76e88d1fd89883629c4c8d4177d27f5376`. GitHub compare of that commit to the named active branch returned **identical, 0 ahead, 0 behind**; fetching the commit independently confirmed its checkpoint message and SHA. The U239 report's reviewed starting HEAD was `2c6d4264148daace5703b02ee39e80abecc32940`; the final U239 checkpoint is six commits later, all documentation/checkpoint updates. No source drift was found.

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | 812-line checker; forbidden inline-script patterns and scan boundary |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 1,431 lines; 252 statically counted `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224-line static intake-only preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | 36-line security requirements |

All four blobs were fetched from the active branch. Their pins match the immediately preceding U239 audit.

## Verified repository observations

1. The checker's `FORBIDDEN_SCRIPT` tuple has explicit lexical entries for APIs such as `WebSocket`, `EventSource`, `WebTransport` and `RTCPeerConnection`, but **no WebCodecs-specific entry** and no entries for `VideoEncoder`, `VideoDecoder`, `AudioEncoder`, `AudioDecoder`, `ImageDecoder`, `VideoFrame` or `AudioData`. The checker extracts inline `<script>` blocks and applies the tuple to their joined text (lines 149–155). A direct WebCodecs identifier is therefore not rejected by a WebCodecs-specific lexical rule in this checker.
2. The focused test module contains no occurrence of `WebCodecs`, `VideoEncoder`, `VideoDecoder` or `ImageDecoder`. Its 252 test-method count is static inventory only; there is no WebCodecs-specific positive/negative mutation fixture, queue/lifecycle assertion or frame/data release test.
3. The preview contains none of the WebCodecs API identifiers. Its approved workflow is a local, session-only source draft plus metadata-only file inventory; Run is disabled. It does not need media decode/encode, codec capability probing, camera/microphone capture, or a codec worker.
4. `SECURITY.md` establishes general outbound-network, resource, authorization, retention and cleanup requirements for a future public execution service, but contains no explicit WebCodecs policy for codec configuration/probing, malformed media inputs, hardware/GPU resource exhaustion, frame queues, worker transfer or deterministic codec teardown.
5. The audit does not establish that WebCodecs is present in the preview, instantiated by the product, reachable in a target wrapper, or supported on any target device. Absence of API-specific guard/fixture is a checker/test coverage finding, not proof of an exploitable path or a runtime vulnerability.

**VERIFIED:** exact source pins; no WebCodecs-specific checker pattern or focused test fixture; no WebCodecs identifier in the preview or SECURITY policy.  
**INFERRED:** the current inline-script checker does not block canonical direct WebCodecs identifiers by an API-specific rule. This is not proof that every such expression passes every other structural check, nor a claim about indirect or externally supplied access.

## API and security implications

The W3C WebCodecs specification defines low-level interfaces for audio, video and image decoding/encoding. The API provides raw frame/sample representations and encoded chunks, with asynchronous codec control and output callbacks. Implementations may support different codec combinations; application code must not assume a particular codec or hardware acceleration is available. The API exposes configuration-support probing, which can reveal device/browser codec capabilities.

The resource boundary is material. W3C describes codec system resources including CPU memory, GPU memory and exclusive handles to hardware codec resources; these can be exhausted quickly and should be released promptly. `VideoFrame` and `AudioData` hold references to media resources; `close()` releases the reference held by that object. Transfer moves the resource reference and closes the source object. MDN warns that active frame counts and unbounded encode/decode queues can consume substantial GPU memory and cause process failure; queue sizes and explicit close/flush discipline matter. A browser's ability to reclaim codecs is not a substitute for application-level bounds or lifecycle management.

The W3C security considerations identify exposure of underlying platform codecs as an attack surface: malformed media and unusual sequences of low-level control operations can reach codec implementations that higher-level media APIs previously invoked more indirectly. The specification expects implementation hardening such as fuzzing and restricted-privilege codec processes; those are browser-vendor mitigations, not controls that a PocketCode application can assume or independently verify. W3C privacy considerations also identify codec capability probing, output bytes, timing and resource limits as possible fingerprinting signals.

For Slice 1, WebCodecs is outside the approved static intake contract. Do not add media processing, codec capability probing, worker transfer or hidden frame pipelines to the preview. Any future owner-approved media feature would need a narrowly defined purpose and input provenance; codec/container allowlists appropriate to that purpose; bounded dimensions, duration, frame/sample count, queue depth, memory and CPU; validation of malformed or adversarial inputs; explicit worker and transfer ownership; deterministic `close()`/abort/flush behavior on success, failure, navigation and cancellation; privacy review for capability/timing probes; and target-browser compatibility evidence. These are design requirements for a future decision, not current product implementation.

## M240-01 — focused regression proposal (owner-gated)

If the static intake contract is intended to prohibit native WebCodecs:
- Add inert source-string mutation fixtures for representative direct constructors (at least `VideoEncoder` and `VideoDecoder`; decide explicitly whether audio and `ImageDecoder` require their own coverage).
- Decide whether separate fixtures are required for supplied codec objects and frame/data operations (`encode()`, `decode()`, `flush()`, `reset()`, `close()`, `VideoFrame`/`AudioData` construction and transfer). Constructor-token coverage alone would not demonstrate object-method/lifecycle coverage.
- Add positive controls for harmless prose mentioning codecs, ordinary `<video>`/`<audio>` markup where permitted, and the already-approved local preview interactions. Do not ban generic canvas, typed arrays, workers, or unrelated media abstractions without a separate scope decision.
- Keep U212 capture, U223 Web Audio, U224 media-element playback, U222 WebGPU and U236–U239 transport boundaries separate. Do not claim this unit closes aliases/computed/indirect invocation, external scripts or wrapper-supplied objects.
- Any later fixtures must remain inert source text; do not instantiate codecs, probe configurations, decode/encode media, access capture devices, allocate GPU resources or run browser/device tests without the relevant owner gate.

M240-01 is a proposal only. It does not authorize checker/test edits or runs, codec implementation, media ingestion, workers, capture, networking, endpoint selection, runtime/provider/host/storage/transport selection, deployment or spend.

## Evidence and disposition

- **VERIFIED:** active branch equals U239 final checkpoint; exact checker/test/preview/SECURITY pins; no API-specific guard/fixture or preview use; general security policy lacks WebCodecs-specific controls; W3C/MDN/Chrome technical facts reviewed.
- **INFERRED:** the present checker lacks direct WebCodecs identifier rejection; indirect, computed, aliased and supplied-object paths are not established by this lexical inventory.
- **UNKNOWN:** target-wrapper support, actual runtime exposure, codec availability, host/browser sandboxing, any product requirement for media processing, and any existing codec usage outside the inspected preview.
- **NOT RUN:** checker, Python tests, CI, browser, codec support probing, encode/decode, malformed-media fuzzing, worker transfer, media capture, GPU/resource measurement, network observation, device, runtime, provider or host validation.
- **UNCHANGED:** no checker/test/preview/SECURITY edits or runs; no media access, codec instantiation, endpoint, provider, host, account, workload, deployment, spend, PR or Issue #1 action.
- Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED. M240-01 remains owner-gated.

## Public technical references

- W3C, [WebCodecs Working Draft, 19 November 2026](https://www.w3.org/TR/2026/WD-webcodecs-20261119/) — codec interfaces, queues, resource reclamation, security and privacy considerations.
- MDN, [WebCodecs API](https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API) — audio/video/image interfaces, raw frames and encoded chunks, worker availability.
- MDN, [Using the WebCodecs API](https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API/Using_the_WebCodecs_API) — queue management, flush/close and explicit frame release.
- MDN, [VideoEncoder](https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder) — secure-context and Dedicated Worker availability notes, queue/state API.
- Chrome for Developers, [Video processing with WebCodecs](https://developer.chrome.com/docs/web-platform/best-practices/webcodecs) — worker processing and transferable frame handling.
