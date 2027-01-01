# Unit 1047 — MediaRecorder boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use MediaRecorder. `MediaRecorder` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize media recording.

`new MediaRecorder` lets script record audio or video streams. That can capture media after static checks have passed. It is distinct from getUserMedia and from ordinary media elements.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `MediaRecorder` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `MediaRecorder` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch MediaRecorder construction made later.
2. The test module has no MediaRecorder fixture. Not a test run.
3. The preview script does not construct a `MediaRecorder`.
4. `SECURITY.md` does not define a media-recording policy.

**VERIFIED:** no `MediaRecorder` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new MediaRecorder(stream)` call in inline script is not covered by a media-recording prohibition. The existing bans can still fail if those names appear. No claim covers getUserMedia.

## Boundary and threat considerations

The relevant surface is `new MediaRecorder(stream)`. A script can record live media to a blob. The preview's safety argument depends on no media capture beyond the current page.

MediaRecorder stays outside Slice 1. A future proposal must separately name which streams may be recorded and how the no-recording boundary remains in force. Do not treat getUserMedia as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1047-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `MediaRecorder`.
- Add an inert fixture that constructs a MediaRecorder without starting it.
- Keep a positive control that the existing media elements remain allowed.
- State that lexical checks do not cover getUserMedia.

M1047-01 does not authorize checker or test edits, media recording, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `MediaRecorder` absence.
- **INFERRED:** no media-recording-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, media recorder, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1047-01 remains owner-gated.

**Unit 1047 result:** a distinct `MediaRecorder` boundary is documented. Do not implement M1047-01 without owner approval.
