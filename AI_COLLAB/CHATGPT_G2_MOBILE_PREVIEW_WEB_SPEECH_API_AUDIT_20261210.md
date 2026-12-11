# Unit 225 — Web Speech API recognition and synthesis audit

**Date:** 2026-12-10  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `e3529de4e85a29b907aded7ec6427a1c444a12a9`  
**Scope:** direct Web Speech API speech recognition (microphone/audio-track speech input and transcript events) and speech synthesis (text-to-speech queue/output). Static repository review and public documentation only; no microphone, audio track, speech service, language pack, voice list, utterance or audio output was accessed or invoked.

## Scope and separation

The Web Speech API is a distinct browser interface with two related surfaces:
- **Speech recognition:** `SpeechRecognition` / `webkitSpeechRecognition`, direct construction, `start()`, `stop()`, `abort()`, recognition configuration, on-device availability/install methods, and result/audio/speech event handlers.
- **Speech synthesis:** `window.speechSynthesis`, `SpeechSynthesisUtterance`, `speak()`, queue controls (`pause()`, `resume()`, `cancel()`), voice enumeration and voice selection.

U223 covers Web Audio graph/output; U224 covers HTML audio/video media-element playback. U212 covers media capture and device enumeration. U225 is distinct: `SpeechRecognition.start()` can directly request microphone speech input without the page calling `getUserMedia()`; it can also accept an existing audio track. Recognition results expose transcript text to page code, and synthesis can speak page-provided text. The audio-track overload does not make U212's capture/device boundary part of this audit.

In scope: direct standard and common `webkit`-prefixed recognition constructors/globals, `SpeechRecognition.start/stop/abort`, direct configuration including `processLocally`, `available()` and `install()`, direct result/event handler registration, direct `speechSynthesis` access, utterance construction, `speak/pause/resume/cancel/getVoices` and voice selection. Out of scope: `getUserMedia()` / device enumeration, audio-track creation/capture, media-element playback/source loading, Web Audio, remote-service network internals, OS-level voice assistants, native APIs, browser settings, Permissions-Policy deployment configuration, aliases/computed/indirect invocation, and actual service/provider/device validation.

## Exact repository source pins

The active branch ref resolved to reviewed HEAD `e3529de4e85a29b907aded7ec6427a1c444a12a9`. Its latest five commits:
1. `e3529de4e85a29b907aded7ec6427a1c444a12a9` — record U224 checkpoint;
2. `c78365d6e917ce3295fe7facae072b2d9c5c9242` — record U224 START_HERE;
3. `adeb64f1967be40d78a50dfa3d16c3f3df4943da` — record U224 NEXT_TASK;
4. `f4ee9a5175ce49ecd25f78e55b89cdefffc036d7` — record U224 STATE;
5. `c3371dfa7d9433a15a43a4cab146dfca13bae481` — record U224 INDEX.

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | 812 lines; forbidden inline-script patterns and static markup checks |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 1,431 lines; 252 statically counted `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224-line intake-only preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | 36-line security checklist |

All four source blobs are unchanged from U224. The U224 audit and active branch HEAD were also inspected; U224 did not include Web Speech API.

## Verified repository observations

1. The checker's `FORBIDDEN_SCRIPT` tuple has no `SpeechRecognition`, `webkitSpeechRecognition`, `SpeechSynthesis`, `speechSynthesis`, `SpeechSynthesisUtterance`, or speech-specific event/method predicate.
2. The checker extracts inline `<script>` blocks and applies the forbidden tuple to that text. The relevant scanner is at lines 149–155 of the pinned checker. Thus direct speech API calls inside inline script are not matched by a speech-specific rule.
3. A full-file scan of the pinned test module found no standard or prefixed recognition/synthesis interface names, `processLocally`, or `on-device-speech-recognition`. The 252 `test_*` count is static inspection, not test execution; there are no focused Web Speech mutation fixtures.
4. The full pinned 224-line preview contains no standard/prefixed Web Speech API identifiers or speech event names. It does not request microphone speech input or synthesize speech.
5. `SECURITY.md` has no explicit speech recognition, transcript handling, voice synthesis, recording indication or remote speech-processing policy.
6. The prior U212 media-capture and U223/U224 audio-output audits do not test this API's direct recognition/synthesis methods. This is a distinct API-specific coverage gap, not a claim that no audio capabilities have been reviewed.

## Finding — speech input/output is outside explicit checker coverage

**VERIFIED:** the pinned checker and focused test suite contain no Web Speech-specific guard or fixture; the preview does not use the API; and the security checklist has no explicit speech policy.

**INFERRED:** direct inline-script use of standard or `webkit`-prefixed speech recognition/synthesis interfaces is not rejected by a speech-specific checker predicate. This is a static source finding only; it does not establish that a particular browser exposes the API or that a speech session/output can start.

The Web Speech API has materially different privacy and capability profiles for its two halves:
- MDN describes `SpeechRecognition` as limited availability. `start()` begins listening to microphone audio by default, or accepts a `MediaStreamTrack`; results are delivered through events. Some browsers use a server-based recognition engine by default, so audio may be sent to a web service. The newer `processLocally` setting can require on-device recognition, but language packs may need installation and support varies.
- The 27 October 2026 WICG Draft Community Group Report says speech input sessions should start only with explicit, informed user consent and users should receive an obvious recording indication. It states `processLocally` defaults to false; in that mode speech data might be sent to a remote server. It also distinguishes local and remote synthesis voice services through `SpeechSynthesisVoice.localService` / `voiceURI`. This is a draft report, not a claim of universal browser conformance.
- MDN describes `SpeechSynthesis` and `speak()` as widely available. A `SpeechSynthesisUtterance` contains the text to be spoken; `speak()` adds it to a queue, while pause/resume/cancel control speech output. The voice list can expose voice names, languages and service URIs. Depending on the selected voice, synthesis may involve local or remote service; do not assume all speech text remains on-device.

These controls and browser prompts are user-agent safeguards, not PocketCode checker policy. In particular, speech recognition can introduce microphone access and possible remote transmission of user speech, while synthesis can produce audible output and may process the submitted text through a speech service. Recognition transcripts are also content returned to page code and may be used to initiate subsequent actions. This audit does not infer that any such action occurs in the current preview.

## M225-01 — bounded regression proposal (owner-gated)

If Slice 1 is intended to exclude speech I/O and speech-service interaction, consider inert source-only checker fixtures for:
- `SpeechRecognition` and `webkitSpeechRecognition` construction/access, plus direct `start()`, `stop()` and `abort()`;
- direct `SpeechRecognition.available()` / `install()` and `processLocally` configuration;
- direct `window.speechSynthesis`, `SpeechSynthesisUtterance`, and `speak()` / queue-control calls;
- speech-specific event-handler registration and voice enumeration/selection only if the intended policy is to prohibit the entire interface rather than session start/output alone.

Use narrow API-aware patterns and positive controls for ordinary prose containing “speech”, “voice”, “recognition”, “start”, “speak”, “result” or “audio”. Do not broadly ban generic words or event APIs. Keep aliases/computed/indirect invocation and the separately scoped media-capture/audio-output boundaries distinct.

**Owner gate:** M225-01 is a proposal only. It does not authorize checker/test edits, adding speech features, requesting microphone access, reading audio tracks, accessing transcripts/voice lists, downloading language packs, starting recognition, synthesizing speech, browser/device tests, Permissions-Policy or deployment changes, runtime/provider/host/storage/transport/origin selection, or spend.

## Evidence and limits

- **VERIFIED:** active branch HEAD/latest five; exact checker/test/preview/SECURITY blob pins; no speech API tokens in those files; checker scans inline scripts with a fixed forbidden-pattern list; no focused speech fixture or preview use.
- **INFERRED:** direct scoped Web Speech API calls are not rejected by a speech-specific checker rule.
- **UNKNOWN:** browser/API availability; microphone permission and recording UI; whether a browser uses local or remote recognition/synthesis; voice service location; language-pack state; applied Permissions Policy; deployed origin behavior.
- **NOT RUN:** checker, Python tests, CI, browser, microphone/audio track access, recognition, transcript processing, language-pack installation, voice enumeration, synthesis or device validation.
- **UNCHANGED:** no source/test/preview/SECURITY/deployment edits; no account, provider workload, external submission or spend.
- **OWNER GATE:** M225-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 225 result:** Web Speech API recognition and synthesis are a distinct, currently unused input/output surface with no explicit checker/test guard. Next: U226 — refresh the live queue and inspect a genuinely separate, unreviewed boundary.

## Public technical references

- WICG, [Web Speech API — Draft Community Group Report, 27 October 2026](https://wicg.github.io/speech-api/) (speech-input consent/recording indication; local vs remote recognition/synthesis; `processLocally`; voice service metadata).
- MDN, [Web Speech API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API) and [Using the Web Speech API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API/Using_the_Web_Speech_API) (two API surfaces; recognition and synthesis operation).
- MDN, [SpeechRecognition](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition) and [start()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechRecognition/start) (limited availability; microphone/audio-track recognition; results).
- MDN, [SpeechSynthesis](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis) and [speak()](https://developer.mozilla.org/en-US/docs/Web/API/SpeechSynthesis/speak) (utterance queue and speech controls).
