# Unit 351 — window.name boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `e82a02e32b2b7af9e23b925706d639fcc9433c27`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the window name. `window.name` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize name reads or writes.

`window.name` lets script read or set the browsing context name. That can affect targeting after static checks have passed. It is distinct from ordinary window.open and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `window.name` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `window.name` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch name operations made later.
2. The test module has no window.name fixture. Not a test run.
3. The preview script does not access `window.name`.
4. `SECURITY.md` does not define a window-name policy.

**VERIFIED:** no `window.name` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.name` read or assignment in inline script is not covered by a name prohibition. Existing window.open bans do not cover this. No claim covers other targeting paths.

## Boundary and threat considerations

The relevant surface is `window.name`. A script can read or set the context name. The preview's safety argument depends on no unexpected name manipulation beyond the current page session.

Window name stays outside Slice 1. A future proposal must separately name which name operations may be used and how the no-telemetry boundary remains in force. Do not treat window.open as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M351-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `window.name`.
- Add an inert fixture that checks for `window.name` without reading or writing.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other targeting APIs or indirect paths.

M351-01 does not authorize checker or test edits, name operations, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `window.name` absence.
- **INFERRED:** no window.name-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, window.name, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M351-01 remains owner-gated.

**Unit 351 result:** a distinct `window.name` boundary is documented. Do not implement M351-01 without owner approval.
