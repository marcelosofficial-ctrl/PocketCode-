# Unit 371 — window.length boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `9ad4e583927fce0df0b52ef8274a3f09bd470fa3`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the window length. `window.length` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize length reads. Note: window.frames was audited as U368.

`window.length` lets script read the number of frames. That can expose frame structure after static checks have passed. It is distinct from frames and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `length` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `window.length` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch length queries made later.
2. The test module has no window.length fixture. Not a test run.
3. The preview script does not access `window.length`.
4. `SECURITY.md` does not define a length policy.

**VERIFIED:** no `window.length` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.length` read in inline script is not covered by a length prohibition. The U368 frames audit does not cover this. No claim covers other frame paths.

## Boundary and threat considerations

The relevant surface is `window.length`. A script can read the frame count. The preview's safety argument depends on no unexpected frame-structure queries beyond the current page session.

Window length stays outside Slice 1. A future proposal must separately name which length reads may be used and how the no-telemetry boundary remains in force. Do not treat frames as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M371-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `window.length`.
- Add an inert fixture that checks for `window.length` without reading.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other frame APIs or indirect paths.

M371-01 does not authorize checker or test edits, length queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `window.length` absence.
- **INFERRED:** no window.length-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, window.length, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M371-01 remains owner-gated.

**Unit 371 result:** a distinct `window.length` boundary is documented. Do not implement M371-01 without owner approval.
