# Unit 348 — window.location.hash boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `9b0410289788b148cf4a9e35b20bc037ca0c5034`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the location hash. `window.location.hash` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize hash reads or writes. Note: history.pushState was audited as U294.

`window.location.hash` lets script read or set the URL fragment. That can affect navigation state after static checks have passed. It is distinct from pushState and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `location.hash` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `location.hash` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch hash operations made later.
2. The test module has no location.hash fixture. Not a test run.
3. The preview script does not access `location.hash`.
4. `SECURITY.md` does not define a hash policy.

**VERIFIED:** no `location.hash` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `location.hash` read or assignment in inline script is not covered by a hash prohibition. The U294 pushState audit does not cover this. No claim covers other location paths.

## Boundary and threat considerations

The relevant surface is `window.location.hash`. A script can read or set the fragment identifier. The preview's safety argument depends on no unexpected fragment manipulation beyond the current page session.

Location hash stays outside Slice 1. A future proposal must separately name which hash operations may be used and how the no-telemetry boundary remains in force. Do not treat pushState as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M348-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `location.hash`.
- Add an inert fixture that checks for `location.hash` without reading or writing.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other location APIs or indirect paths.

M348-01 does not authorize checker or test edits, hash operations, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `location.hash` absence.
- **INFERRED:** no location.hash-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, location.hash, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M348-01 remains owner-gated.

**Unit 348 result:** a distinct `location.hash` boundary is documented. Do not implement M348-01 without owner approval.
