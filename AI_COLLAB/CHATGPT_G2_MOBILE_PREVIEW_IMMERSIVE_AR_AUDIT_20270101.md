# Unit 1090 — immersive-ar boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use immersive AR. `immersive-ar` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize AR sessions.

`requestSession('immersive-ar')` lets script start an augmented-reality session. That can overlay content on the camera after static checks have passed. It is distinct from ordinary WebXR and from canvas drawing.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `immersive-ar` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `immersive-ar` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch AR session requests made later.
2. The test module has no immersive-ar fixture. Not a test run.
3. The preview script does not request an `immersive-ar` session.
4. `SECURITY.md` does not define an AR policy.

**VERIFIED:** no `immersive-ar` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `requestSession('immersive-ar')` call in inline script is not covered by an AR prohibition. The existing bans can still fail if those names appear. No claim covers ordinary WebXR or canvas.

## Boundary and threat considerations

The relevant surface is `requestSession('immersive-ar')`. A script can overlay graphics on the real world. The preview's safety argument depends on no AR sessions beyond the current page.

Immersive AR stays outside Slice 1. A future proposal must separately name which AR modes may be used and how the no-AR boundary remains in force. Do not treat ordinary WebXR as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1090-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `immersive-ar`.
- Add an inert fixture that checks for the session mode without requesting it.
- Keep a positive control that the existing canvas remains allowed.
- State that lexical checks do not cover ordinary WebXR.

M1090-01 does not authorize checker or test edits, immersive AR, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `immersive-ar` absence.
- **INFERRED:** no AR-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, AR, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1090-01 remains owner-gated.

**Unit 1090 result:** a distinct `immersive-ar` boundary is documented. Do not implement M1090-01 without owner approval.
