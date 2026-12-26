# Unit 474 — getUserMedia boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `getUserMedia`. `getUserMedia` and `navigator.mediaDevices` are absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a camera or microphone.

`navigator.mediaDevices.getUserMedia()` asks for a live camera or microphone stream. U475 covers `getDisplayMedia`, which is screen capture. The preview's file input selects files. It does not open a camera.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`getUserMedia` and `navigator.mediaDevices` were re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getUserMedia` pattern and no `mediaDevices` pattern.
2. The test module has no getUserMedia fixture. Not a test run.
3. The preview does not request a camera or a microphone.
4. `SECURITY.md` does not define a media-capture policy.

**VERIFIED:** no `getUserMedia` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `getUserMedia({video:true})` call is not covered by the file-input checks or by U475. No claim covers an `<input capture>` attribute, which was not this method, or indirect paths.

## Boundary and threat considerations

The relevant surface is `getUserMedia` and the resulting `MediaStream`. A grant turns on the camera or microphone. The stream can be recorded or sent. This preview only lists chosen file names and sizes. A camera is not permission to capture the user.

`getUserMedia` stays outside Slice 1. A future proposal must separately name which device and whether any byte may leave the page. Do not treat the file input as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M474-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getUserMedia`.
- Add an inert fixture that calls `getUserMedia` and does not call `getDisplayMedia`.
- Keep a positive control that the current file input remains allowed.
- State that lexical checks do not cover an `capture` attribute unless that unit is added, and do not cover indirect paths.

M474-01 does not authorize checker or test edits, camera or microphone access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getUserMedia` and `navigator.mediaDevices` absence.
- **INFERRED:** no getUserMedia-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, media, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M474-01 remains owner-gated.

**Unit 474 result:** a distinct `getUserMedia` boundary is documented. Do not implement M474-01 without owner approval.
