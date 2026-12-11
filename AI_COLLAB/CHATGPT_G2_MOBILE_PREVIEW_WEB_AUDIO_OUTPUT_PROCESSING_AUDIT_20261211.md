# Unit 223 — mobile-preview Web Audio API output and processing audit

**Date:** 2026-12-11  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `a9909980cde1ec2a5643f7421031d9fb67ed9d31`  
**Scope:** direct Web Audio API graph construction, real-time/offline audio processing, output routing and lifecycle/metadata access. Static repository review and public-spec research only; no audio context, output device, sound, worklet, microphone or audio data was created or accessed.

## Scope separation

This is a distinct browser audio-generation/processing surface. U212 covered microphone/camera/screen capture and media-device enumeration; it did not audit Web Audio graph synthesis/output. U213 covered Bluetooth/USB/Serial/HID peripheral APIs, not the browser audio graph. U219 covered direct device vibration, and U220's Gamepad actuator audit concerned controller haptics. U223 does not repeat those scopes.

Bounded direct surface:
- `AudioContext` and `OfflineAudioContext` construction; `BaseAudioContext` state, sample-rate, current-time and destination access;
- common direct source/processing graph construction, including oscillator/buffer sources, gain, analyser and destination connections;
- real-time output lifecycle through `resume()`, `suspend()`, `close()`, state-change observation and direct output-timing/latency metadata;
- direct `AudioContext.setSinkId()` / sink metadata where present, as output-routing controls.

Explicit exclusions:
- microphone/input capture and `MediaStreamAudioSourceNode` (U212 media-capture boundary);
- `AudioWorklet.addModule()` and worklet script loading/processor code (script/resource-loading boundary; not treated as a new execution primitive in this audit);
- HTML `<audio>`/`<video>` element playback, Media Session, Audio Output Devices API permission/selection as an independent API, WebRTC, aliases, computed/indirect invocation, and native audio APIs;
- browser autoplay implementation, OS mixer/driver behavior, physical output-device behavior and actual deployed Permissions Policy.
The scope does not claim exhaustive coverage of every AudioNode subtype or every vendor extension.

## Exact repository source pins

All four files were fetched from live branch HEAD `a9909980cde1ec2a5643f7421031d9fb67ed9d31`:

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | 812 lines; no Web Audio API tokens or dedicated audio predicate |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 1,431 lines / 252 test methods; no scoped API token or audio-specific fixture |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224 lines; no scoped Web Audio API token |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | 36 lines; no explicit audio-output/processing capability policy |

The checker scans inline script blocks against its explicit `FORBIDDEN_SCRIPT` patterns. That tuple contains no Web Audio API predicate. The focused test module was scanned for `AudioContext`, `OfflineAudioContext`, `AudioWorklet`, `AudioNode`, `AudioDestinationNode`, representative source/node factory methods, output sink/timing terms and related API names; none were present. The current preview was scanned for the same terms and contains no match. `SECURITY.md` contains no explicit Web Audio/audio-output policy.

## Finding — direct Web Audio graph and output access are outside explicit checker coverage

**VERIFIED:** the pinned checker has no dedicated Web Audio predicate; the 252-method regression module has no scoped token or focused fixture; the current preview has no scoped Web Audio API use; and the security checklist does not explicitly address browser audio generation/output or audio-graph processing.

**INFERRED:** direct inline-script mutations that construct an `AudioContext`/`OfflineAudioContext`, build ordinary source/gain/analyser graphs, connect to an output destination, resume/suspend/close a context or read output timing/latency are not rejected by a Web-Audio-specific checker rule. This is a static coverage gap, not evidence of active audio behavior, a demonstrated browser escape, or proof that an output device is available.

The W3C Web Audio specification defines an audio graph of connected nodes. A real-time `AudioContext` routes its destination to an output device and can produce a signal directed at the user; `OfflineAudioContext` renders without real-time output. A context may begin suspended, and user agents may require sticky user activation before allowing it to run. This is a meaningful browser side-effect surface even though browser autoplay policies can constrain when sound begins.

The specification's security/privacy discussion identifies several relevant limits and risks:
- sample rate, output channel configuration, latency and timing information can contribute to device/browser fingerprinting;
- audio processing characteristics, including oscillator/compressor output and timing, can expose implementation-dependent entropy;
- audio output can be used to interact with sound-actuated devices in some environments, including through signals that may not be perceived as ordinary audible output;
- real-time/offline contexts and audio processing can consume CPU, power and audio resources; the older Web Audio specification explicitly cautions that context creation may involve a high-priority thread or low-latency audio stream;
- microphone access is not granted by Web Audio itself and remains a separate Media Capture permission boundary.

MDN describes user-gesture/autoplay restrictions as browser policy and recommends creating or resuming contexts from a user action. That mitigation is not a PocketCode static checker predicate and does not prove the policy/configuration of any deployed environment.

## M223-01 — bounded regression proposal (owner-gated)

If Slice 1 must explicitly exclude browser-generated audio and audio-graph processing, consider inert source-only mutation fixtures for:
1. direct `new AudioContext()` and `new OfflineAudioContext(...)` construction;
2. representative oscillator/buffer source and gain/analyser node creation;
3. direct graph connection to `context.destination`;
4. direct `resume()`, `suspend()`, `close()` and state-change observation;
5. direct output timing/latency/sample-rate reads, if those are included in the intended policy boundary.

Use exact API-oriented patterns and positive controls for ordinary text mentioning audio, unrelated DOM controls, and existing copy/paste behavior. Keep the guard scope aligned with what the checker actually recognizes. Do not use broad terms such as `audio`, `sound` or `context` as standalone forbidden tokens.

**Owner gate:** M223-01 is a proposal only. It does not authorize checker/test edits, creation or resumption of audio contexts, playback or synthesis, worklet registration/module loading, microphone access, output-device selection, audio data processing, browser/device testing, deployment-policy changes, native integration, runtime/provider/host/storage/transport/origin selection or spend.

## Evidence and limits

- **VERIFIED:** live branch HEAD; exact source blob pins; static API-token scans; no dedicated Web Audio checker predicate, focused test fixture, preview use or explicit SECURITY policy.
- **INFERRED:** direct scoped Web Audio source is outside Web-Audio-specific checker coverage.
- **UNKNOWN:** browser autoplay policy, output device availability, actual origin permissions/policy, OS audio routing, hardware/driver behavior and whether any deployed environment exposes the APIs.
- **NOT RUN:** checker, Python tests, CI, browser, AudioContext/OfflineAudioContext construction, audio rendering/playback, worklet, output sink selection, microphone or device validation.
- **UNCHANGED:** no checker/test/preview/SECURITY/deployment edits; no spend, account, provider workload or external submission.
- **OWNER GATE:** M223-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 223 result:** direct Web Audio graph construction and audio output/processing are a distinct, currently unused browser capability with no explicit checker/test guard. Next: U224 — refresh the live queue and select a genuinely separate, unreviewed boundary.

## Public technical references

- W3C, [Web Audio API 1.1](https://www.w3.org/TR/webaudio/) (AudioContext real-time output, graph model, user-activation start condition, output timing and security/privacy considerations).
- W3C, [Web Audio API 1.1 Working Draft, 22 September 2026](https://www.w3.org/TR/2026/WD-webaudio-1.1-20260922/) (audio graph, AudioWorklet separation, fingerprinting and resource/privacy discussion).
- MDN, [Web Audio API best practices](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Best_practices) (browser autoplay policy and user-gesture guidance).
- MDN, [Background audio processing using AudioWorklet](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Using_AudioWorklet) (worklet module loading and processing-thread distinction).
