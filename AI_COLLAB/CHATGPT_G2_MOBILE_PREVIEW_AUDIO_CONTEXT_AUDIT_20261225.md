# Unit 652 — AudioContext boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `AudioContext`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a Web Audio context.

`new AudioContext()` creates a graph that can play sound, analyze a microphone, or fingerprint the device. U640 covered `MediaRecorder`. A speech-synthesis file already exists and is not this constructor. The preview does not create an `AudioContext`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`AudioContext` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `AudioContext` pattern.
2. The test module has no AudioContext fixture. Not a test run.
3. The preview does not construct an `AudioContext`.
4. `SECURITY.md` does not define a Web Audio policy.

**VERIFIED:** no `AudioContext` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new AudioContext` call is not covered by U640. No claim covers `OfflineAudioContext` or `AudioWorklet` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `AudioContext`. The graph can play a tone, read microphone samples, or expose small timing differences that identify the device. This preview is silent. An audio context is not permission to process sound.

`AudioContext` stays outside Slice 1. A future proposal must separately name `OfflineAudioContext`. Do not treat U640 as this constructor.

Upstream specification and browser support were **NOT RESEARCHED**.

## M652-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `AudioContext`.
- Add an inert fixture that constructs an `AudioContext` and does not construct a `MediaRecorder`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `OfflineAudioContext` unless that name is added, and do not cover indirect paths.

M652-01 does not authorize checker or test edits, audio, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `AudioContext` absence.
- **INFERRED:** no AudioContext-specific direct guard. `OfflineAudioContext` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, audio, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M652-01 remains owner-gated.

**Unit 652 result:** a distinct `AudioContext` boundary is documented. Do not implement M652-01 without owner approval.
