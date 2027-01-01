# Unit 1084 — WebGL2 boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use WebGL2. `webgl2` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize WebGL2.

`canvas.getContext('webgl2')` lets script use WebGL 2.0 features. That can render with more advanced GPU capabilities after static checks have passed. It is distinct from WebGL 1 and from ordinary 2D canvas.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `webgl2` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `webgl2` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch WebGL2 context creation made later.
2. The test module has no webgl2 fixture. Not a test run.
3. The preview script does not call `getContext('webgl2')`.
4. `SECURITY.md` does not define a WebGL2 policy.

**VERIFIED:** no `webgl2` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `canvas.getContext('webgl2')` call in inline script is not covered by a WebGL2 prohibition. The existing bans can still fail if those names appear. No claim covers WebGL 1 or ordinary 2D canvas.

## Boundary and threat considerations

The relevant surface is `getContext('webgl2')`. A script can use WebGL 2.0. The preview's safety argument depends on no GPU drawing beyond the current page.

WebGL2 stays outside Slice 1. A future proposal must separately name which WebGL 2 features may be used and how the no-GPU boundary remains in force. Do not treat WebGL 1 as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1084-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `webgl2`.
- Add an inert fixture that checks for `getContext('webgl2')` without calling it.
- Keep a positive control that the existing 2D canvas remains allowed.
- State that lexical checks do not cover WebGL 1.

M1084-01 does not authorize checker or test edits, WebGL2, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `webgl2` absence.
- **INFERRED:** no WebGL2-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, WebGL2, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1084-01 remains owner-gated.

**Unit 1084 result:** a distinct `webgl2` boundary is documented. Do not implement M1084-01 without owner approval.
