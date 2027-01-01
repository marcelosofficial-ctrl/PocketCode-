# Unit 1004 — speechSynthesis boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use speech synthesis. `speechSynthesis` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize text-to-speech.

`speechSynthesis.speak` lets script speak text aloud. That can produce audio output after static checks have passed. It is distinct from ordinary DOM updates.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `speechSynthesis` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `speechSynthesis` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch speech calls made later.
2. The test module has no speechSynthesis fixture. Not a test run.
3. The preview script does not access `speechSynthesis`.
4. `SECURITY.md` does not define a speech-synthesis policy.

**VERIFIED:** no `speechSynthesis` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `speechSynthesis.speak(...)` call in inline script is not covered by a speech prohibition. The existing bans can still fail if those names appear in the source text. No claim covers audio elements.

## Boundary and threat considerations

The relevant surface is `speechSynthesis.speak(utterance)`. A script can produce audible output from page content. The preview's safety argument depends on no unexpected output beyond the visual page.

Speech synthesis stays outside Slice 1. A future proposal must separately name which text may be spoken and how the silent-by-default boundary remains in force. Do not treat the DOM rules as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1004-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `speechSynthesis`.
- Add an inert fixture that creates an utterance without speaking it.
- Keep a positive control that the existing DOM updates remain allowed.
- State that lexical checks do not cover audio elements.

M1004-01 does not authorize checker or test edits, speech, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `speechSynthesis` absence.
- **INFERRED:** no speech-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, speech, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1004-01 remains owner-gated.

**Unit 1004 result:** a distinct `speechSynthesis` boundary is documented. Do not implement M1004-01 without owner approval.
