# Unit 1083 — WebGL boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use WebGL. `webgl` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize WebGL.

`canvas.getContext('webgl')` lets script draw with the GPU. That can render 3D or accelerated 2D after static checks have passed. It is distinct from ordinary 2D canvas.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `webgl` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `webgl` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch WebGL context creation made later.
2. The test module has no webgl fixture. Not a test run.
3. The preview script does not call `getContext('webgl')`.
4. `SECURITY.md` does not define a WebGL policy.

**VERIFIED:** no `webgl` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `canvas.getContext('webgl')` call in inline script is not covered by a WebGL prohibition. The existing bans can still fail if those names appear. No claim covers ordinary 2D canvas.

## Boundary and threat considerations

The relevant surface is `getContext('webgl')`. A script can use the GPU for drawing. The preview's safety argument depends on no GPU drawing beyond the current page.

WebGL stays outside Slice 1. A future proposal must separately name which GPU features may be used and how the no-GPU boundary remains in force. Do not treat ordinary 2D canvas as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1083-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `webgl`.
- Add an inert fixture that checks for `getContext('webgl')` without calling it.
- Keep a positive control that the existing 2D canvas remains allowed.
- State that lexical checks do not cover ordinary 2D canvas.

M1083-01 does not authorize checker or test edits, WebGL, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `webgl` absence.
- **INFERRED:** no WebGL-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, WebGL, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1083-01 remains owner-gated.

**Unit 1083 result:** a distinct `webgl` boundary is documented. Do not implement M1083-01 without owner approval.
