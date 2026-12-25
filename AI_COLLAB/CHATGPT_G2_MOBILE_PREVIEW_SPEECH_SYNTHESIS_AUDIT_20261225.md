# Unit 314 — window.speechSynthesis boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `2eb4c4f4c91d9e477e046ee532cd30a8f08564b7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Web Speech API. `window.speechSynthesis` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize speech synthesis.

`window.speechSynthesis.speak` lets script generate spoken audio. That can produce audible output after static checks have passed. It is distinct from ordinary media bans and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `speechSynthesis` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `speechSynthesis` or `SpeechSynthesisUtterance` pattern. The checker bans network and some media APIs. Those checks read the file text. They do not watch speech requests made later.
2. The test module has no speechSynthesis fixture. Not a test run.
3. The preview script does not access `window.speechSynthesis`.
4. `SECURITY.md` does not define a speech policy.

**VERIFIED:** no `speechSynthesis` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `speechSynthesis.speak(...)` call in inline script is not covered by a speech prohibition. Existing bans can still fail if those names appear in the source text. No claim covers other audio paths.

## Boundary and threat considerations

The relevant surface is `window.speechSynthesis` and `SpeechSynthesisUtterance`. A script can speak arbitrary text. The preview's safety argument depends on no unexpected audio output beyond the current page session.

Web Speech stays outside Slice 1. A future proposal must separately name which speech may be generated and how the no-telemetry boundary remains in force. Do not treat media bans as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M314-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `speechSynthesis` or `SpeechSynthesisUtterance`.
- Add an inert fixture that checks for `speechSynthesis` without speaking.
- Keep a positive control that the existing file-picker code remains allowed.
- State that lexical checks do not cover other audio APIs or indirect paths.

M314-01 does not authorize checker or test edits, speech synthesis, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `speechSynthesis` absence.
- **INFERRED:** no speech-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, speech, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M314-01 remains owner-gated.

**Unit 314 result:** a distinct `speechSynthesis` boundary is documented. Do not implement M314-01 without owner approval.
