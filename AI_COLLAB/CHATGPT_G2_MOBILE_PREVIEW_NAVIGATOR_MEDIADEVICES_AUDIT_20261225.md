# Unit 310 — navigator.mediaDevices boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use MediaDevices. `navigator.mediaDevices` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize media capture.

`navigator.mediaDevices.getUserMedia` lets script request camera or microphone access. That can collect sensitive streams after static checks have passed. It is distinct from ordinary file inputs and from the existing network bans.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `navigator.mediaDevices` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `mediaDevices` or `getUserMedia` pattern. The checker bans network APIs. Those checks read the file text. They do not watch media requests made later.
2. The test module has no mediaDevices fixture. Not a test run.
3. The preview script does not access `navigator.mediaDevices`.
4. `SECURITY.md` does not define a media-capture policy.

**VERIFIED:** no `navigator.mediaDevices` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.mediaDevices.getUserMedia(...)` call in inline script is not covered by a media-capture prohibition. The existing network bans can still fail if those names appear in the source text. No claim covers the file input or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.mediaDevices.getUserMedia` and `enumerateDevices`. A script can obtain a live camera or microphone stream. The preview's safety argument depends on no sensitive capture beyond the current page session.

MediaDevices stays outside Slice 1. A future proposal must separately name which media may be captured and how the no-telemetry boundary remains in force. Do not treat the file-picker rules as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M310-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `mediaDevices` or `getUserMedia`.
- Add an inert fixture that checks for `navigator.mediaDevices` without requesting a stream.
- Keep a positive control that the existing file-picker code remains allowed.
- State that lexical checks do not cover other capture APIs or indirect paths.

M310-01 does not authorize checker or test edits, media capture, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.mediaDevices` absence.
- **INFERRED:** no media-devices-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, media, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M310-01 remains owner-gated.

**Unit 310 result:** a distinct `navigator.mediaDevices` boundary is documented. Do not implement M310-01 without owner approval.
