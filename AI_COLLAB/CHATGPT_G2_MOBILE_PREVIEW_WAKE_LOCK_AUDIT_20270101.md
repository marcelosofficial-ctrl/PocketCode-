# Unit 1014 — navigator.wakeLock boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Screen Wake Lock API. `navigator.wakeLock` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize wake locks.

`navigator.wakeLock.request` lets script prevent the screen from sleeping. That can change device behavior after static checks have passed. It is distinct from ordinary visibility or focus APIs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `wakeLock` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `wakeLock` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch wake-lock requests made later.
2. The test module has no wakeLock fixture. Not a test run.
3. The preview script does not access `navigator.wakeLock`.
4. `SECURITY.md` does not define a wake-lock policy.

**VERIFIED:** no `wakeLock` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.wakeLock.request(...)` call in inline script is not covered by a wake-lock prohibition. The existing bans can still fail if those names appear. No claim covers visibility or focus APIs.

## Boundary and threat considerations

The relevant surface is `navigator.wakeLock.request('screen')`. A script can keep the screen on. The preview's safety argument depends on no unexpected device control beyond the current page.

Wake locks stay outside Slice 1. A future proposal must separately name which locks are allowed and how the normal-device-behavior boundary remains in force. Do not treat the visibility rules as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1014-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `wakeLock`.
- Add an inert fixture that checks for `navigator.wakeLock` without requesting it.
- Keep a positive control that the existing dynamic-code bans remain in force.
- State that lexical checks do not cover visibility APIs.

M1014-01 does not authorize checker or test edits, wake locks, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `wakeLock` absence.
- **INFERRED:** no wake-lock-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, wake lock, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1014-01 remains owner-gated.

**Unit 1014 result:** a distinct `navigator.wakeLock` boundary is documented. Do not implement M1014-01 without owner approval.
