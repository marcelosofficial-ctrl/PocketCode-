# Unit 368 — window.frames boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `4846bbbe350efed350f3c4ea3b702c5f264b29ad`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the frames collection. `window.frames` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize frames access. Note: window.opener was audited as U353; window.frameElement was audited as U357; window.parent was audited as U360; window.top was audited as U363; window.self was audited as U366.

`window.frames` lets script access the collection of frames. That can enable cross-frame communication after static checks have passed. It is distinct from parent, top, opener, and frameElement and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `frames` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `window.frames` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch frames access made later.
2. The test module has no window.frames fixture. Not a test run.
3. The preview script does not access `window.frames`.
4. `SECURITY.md` does not define a frames policy.

**VERIFIED:** no `window.frames` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.frames` access in inline script is not covered by a frames prohibition. The prior frame audits do not cover this. No claim covers other frame paths.

## Boundary and threat considerations

The relevant surface is `window.frames`. A script can access the frames collection. The preview's safety argument depends on no unexpected cross-frame access beyond the current page session.

Frames stays outside Slice 1. A future proposal must separately name which frames operations may be used and how the no-telemetry boundary remains in force. Do not treat parent, top, or opener as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M368-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `window.frames`.
- Add an inert fixture that checks for `window.frames` without accessing.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other frame APIs or indirect paths.

M368-01 does not authorize checker or test edits, frames access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `window.frames` absence.
- **INFERRED:** no window.frames-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, window.frames, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M368-01 remains owner-gated.

**Unit 368 result:** a distinct `window.frames` boundary is documented. Do not implement M368-01 without owner approval.
