# Unit 324 — navigator.wakeLock boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `06c693ffba8bc44dd64bfdc405973ebd170626a7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Screen Wake Lock API. `navigator.wakeLock` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize wake lock requests.

`navigator.wakeLock.request` lets script request that the screen stay on. That can affect device power after static checks have passed. It is distinct from ordinary visibility queries and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `wakeLock` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `wakeLock` or `WakeLock` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch wake-lock requests made later.
2. The test module has no wakeLock fixture. Not a test run.
3. The preview script does not access `navigator.wakeLock`.
4. `SECURITY.md` does not define a wake-lock policy.

**VERIFIED:** no `navigator.wakeLock` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.wakeLock.request(...)` call in inline script is not covered by a wake-lock prohibition. Existing visibility bans do not cover this. No claim covers other power paths.

## Boundary and threat considerations

The relevant surface is `navigator.wakeLock.request`. A script can keep the screen awake. The preview's safety argument depends on no unexpected power-state changes beyond the current page session.

Screen Wake Lock stays outside Slice 1. A future proposal must separately name which locks may be requested and how the no-telemetry boundary remains in force. Do not treat visibility as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M324-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `wakeLock` or `WakeLock`.
- Add an inert fixture that checks for `navigator.wakeLock` without requesting a lock.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other power APIs or indirect paths.

M324-01 does not authorize checker or test edits, wake locks, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `wakeLock` absence.
- **INFERRED:** no wakeLock-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, wakeLock, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M324-01 remains owner-gated.

**Unit 324 result:** a distinct `navigator.wakeLock` boundary is documented. Do not implement M324-01 without owner approval.
