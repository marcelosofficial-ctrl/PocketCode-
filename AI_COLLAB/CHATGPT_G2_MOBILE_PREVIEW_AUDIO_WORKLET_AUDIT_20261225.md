# Unit 667 — AudioWorklet boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `AudioWorklet`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize an audio worklet.

`audioContext.audioWorklet.addModule(url)` loads a processor that runs on the audio thread. U652 covered `AudioContext`. U660 covered `OfflineAudioContext`. The checker forbids `Worker(` and `importScripts(`, which are not this name. The preview does not add an audio worklet.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`AudioWorklet` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name `AudioWorklet`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `AudioWorklet` pattern. It does forbid `Worker(`.
2. The test module has no AudioWorklet fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `AudioWorklet` use.
4. `SECURITY.md` does not define an audio-worklet policy.

**VERIFIED:** no `AudioWorklet` guard, fixture, preview use, or SECURITY policy was found. The `Worker(` ban does not spell `AudioWorklet`.

**INFERRED:** a future `audioWorklet.addModule` call is not covered by U652, U660, or the `Worker(` ban. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `AudioWorklet`. A module on the audio thread can process samples, including microphone samples, outside the page script. This preview does not load one. An audio worklet is not permission to run audio code off the page thread.

`AudioWorklet` stays outside Slice 1. A future proposal must keep it separate from `AudioContext` and from `Worker`. Do not treat U652 as this object.

Upstream specification and browser support were **NOT RESEARCHED**.

## M667-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `AudioWorklet`.
- Add an inert fixture that reads `audioWorklet` and does not call `Worker(` or construct an `AudioContext` by that name alone.
- Keep the existing `Worker(` ban.
- State that lexical checks do not cover indirect paths.

M667-01 does not authorize checker or test edits, audio worklets, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `AudioWorklet` absence; the `Worker(` ban exists.
- **INFERRED:** no AudioWorklet-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, audio, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M667-01 remains owner-gated.

**Unit 667 result:** a distinct `AudioWorklet` boundary is documented. Do not implement M667-01 without owner approval.
