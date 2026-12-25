# Unit 340 — navigator.onLine boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `789abf66118717ae51ea8071d841df42bca0221a`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use online status. `navigator.onLine` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize online-status reads.

`navigator.onLine` lets script query whether the browser is online. That can influence behavior after static checks have passed. It is distinct from ordinary network bans and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `onLine` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `onLine` pattern. The checker bans fetch/WebSocket. Those checks read the file text. They do not watch online-status queries made later.
2. The test module has no onLine fixture. Not a test run.
3. The preview script does not access `navigator.onLine`.
4. `SECURITY.md` does not define an online-status policy.

**VERIFIED:** no `navigator.onLine` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.onLine` read in inline script is not covered by an online-status prohibition. Existing network bans do not cover this. No claim covers other connectivity paths.

## Boundary and threat considerations

The relevant surface is `navigator.onLine`. A script can query connectivity. The preview's safety argument depends on no unexpected connectivity queries beyond the current page session.

Online status stays outside Slice 1. A future proposal must separately name which online queries may be used and how the no-telemetry boundary remains in force. Do not treat network bans as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M340-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `onLine`.
- Add an inert fixture that checks for `navigator.onLine` without reading.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other connectivity APIs or indirect paths.

M340-01 does not authorize checker or test edits, online queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `onLine` absence.
- **INFERRED:** no onLine-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, onLine, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M340-01 remains owner-gated.

**Unit 340 result:** a distinct `navigator.onLine` boundary is documented. Do not implement M340-01 without owner approval.
