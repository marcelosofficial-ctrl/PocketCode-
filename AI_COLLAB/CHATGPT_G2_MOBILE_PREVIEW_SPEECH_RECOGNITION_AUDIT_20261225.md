# Unit 388 — SpeechRecognition boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use speech recognition. `SpeechRecognition` and `webkitSpeechRecognition` are absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a speech-to-text input.

Speech recognition turns microphone audio into text. That is the opposite direction from U314 `speechSynthesis`, which speaks text aloud. U310 `navigator.mediaDevices` does not name a recognizer. The preview's only text input is the labeled textarea.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Both recognition names were re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `SpeechRecognition` or `webkitSpeechRecognition` pattern.
2. The test module has no recognition fixture for `start`, `stop`, or `onresult`. Not a test run.
3. The preview does not construct a recognizer and does not write a transcript into the textarea.
4. `SECURITY.md` does not define a speech-recognition or microphone-transcript policy.

**VERIFIED:** no speech-recognition guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new SpeechRecognition()` or `new webkitSpeechRecognition()` call in inline script is not covered by the speech-synthesis audit or by the media-devices audit. No claim covers a getUserMedia stream that is recognized elsewhere, or indirect paths.

## Boundary and threat considerations

The relevant surface is the constructor, `start()`, and the `result` event. A result is text derived from the microphone, which can be written into the draft. Whether a given browser recognizes that audio on the device or sends it to a server was **NOT RESEARCHED**. Either path is a new input the preview does not have. A browser permission prompt is not an application decision to fill the draft from speech.

Speech recognition stays outside Slice 1. A future proposal must separately name the microphone, where audio is processed, and whether a transcript may enter the textarea. Do not treat U314 or U310 as this API.

## M388-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider forbidden patterns for `SpeechRecognition` and `webkitSpeechRecognition`.
- Add an inert fixture that constructs the prefixed recognizer and does not call `speechSynthesis` or `mediaDevices`.
- Keep a positive control that the existing textarea remains allowed.
- State that lexical checks do not cover indirect paths.

M388-01 does not authorize checker or test edits, speech recognition, microphone capture, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; both recognition names absent.
- **INFERRED:** no speech-recognition-specific direct guard.
- **UNKNOWN:** where a browser processes the audio.
- **NOT RESEARCHED:** current specification, network behavior, and compatibility.
- **NOT RUN:** checker, tests, CI, browser, microphone, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M388-01 remains owner-gated.

**Unit 388 result:** a distinct SpeechRecognition boundary is documented. Do not implement M388-01 without owner approval.
