# Unit 660 — OfflineAudioContext boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `OfflineAudioContext`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize offline audio rendering.

`new OfflineAudioContext(...)` renders audio as fast as possible into a buffer, without playing it. U652 covered `AudioContext`, which is the live context. The preview does not create an `OfflineAudioContext`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`OfflineAudioContext` was re-scanned across those bytes on 2026-12-26. U651, U655, U656, U657, and U659 were not issued.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `OfflineAudioContext` pattern.
2. The test module has no OfflineAudioContext fixture. Not a test run.
3. The preview does not construct an `OfflineAudioContext`.
4. `SECURITY.md` does not define an offline-audio policy.

**VERIFIED:** no `OfflineAudioContext` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new OfflineAudioContext` call is not covered by U652. No claim covers `AudioWorklet` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `OfflineAudioContext`. Rendering can finish in the background and the resulting buffer can be turned into a fingerprint or a file. This preview does not render audio. An offline context is not permission to process sound off the speakers.

`OfflineAudioContext` stays outside Slice 1. A future proposal must keep it separate from `AudioContext`. Do not treat U652 as this constructor.

Upstream specification and browser support were **NOT RESEARCHED**.

## M660-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `OfflineAudioContext`.
- Add an inert fixture that constructs an `OfflineAudioContext` and does not construct an `AudioContext`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `AudioWorklet` unless that name is added, and do not cover indirect paths.

M660-01 does not authorize checker or test edits, audio, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `OfflineAudioContext` absence.
- **INFERRED:** no OfflineAudioContext-specific direct guard. `AudioWorklet` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, audio, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M660-01 remains owner-gated.

**Unit 660 result:** a distinct `OfflineAudioContext` boundary is documented. Do not implement M660-01 without owner approval.
