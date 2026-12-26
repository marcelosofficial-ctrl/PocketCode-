# Unit 745 — speechSynthesis boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `speechSynthesis`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize speech synthesis.

`speechSynthesis.speak(utterance)` speaks text aloud. The preview does not synthesize speech.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`speechSynthesis` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `speechSynthesis` pattern.
2. The test module has no speechSynthesis fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `speechSynthesis` use.
4. `SECURITY.md` does not define a speechSynthesis policy.

**VERIFIED:** no `speechSynthesis` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `speechSynthesis.speak(...)` call is not covered by existing bans. No claim covers `SpeechRecognition` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `speechSynthesis`. Script can speak the draft aloud. This preview does not synthesize speech. Synthesizing speech is not permission to surface the draft as audio.

`speechSynthesis` stays outside Slice 1. A future proposal must separately name `SpeechRecognition`. Do not treat ordinary string handling as this interface.

Upstream specification and browser support were **NOT RESEARCHED**.

## M745-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `speechSynthesis`.
- Add an inert fixture that references `speechSynthesis` and does not call `speak`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `SpeechRecognition` unless that name is added, and do not cover indirect paths.

M745-01 does not authorize checker or test edits, speech synthesis, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `speechSynthesis` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no speechSynthesis-specific direct guard. `SpeechRecognition` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, speech, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M745-01 remains owner-gated.

**Unit 745 result:** a distinct `speechSynthesis` boundary is documented. Do not implement M745-01 without owner approval.
