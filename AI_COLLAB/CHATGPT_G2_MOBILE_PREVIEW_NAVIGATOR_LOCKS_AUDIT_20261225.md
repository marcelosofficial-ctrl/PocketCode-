# Unit 305 — navigator.locks boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Web Locks API. `navigator.locks` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize lock acquisition.

`navigator.locks.request` lets script acquire a named lock that can coordinate across tabs. That can enable cross-tab state after static checks have passed. It is distinct from the existing storage bans and from BroadcastChannel.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `navigator.locks` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `locks` or `navigator.locks` pattern. The checker bans direct storage APIs. Those checks read the file text. They do not watch lock requests made later.
2. The test module has no navigator.locks fixture. Not a test run.
3. The preview script does not access `navigator.locks`.
4. `SECURITY.md` does not define a web-locks policy.

**VERIFIED:** no `navigator.locks` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.locks.request(...)` call in inline script is not covered by a locks prohibition. The existing storage bans can still fail if those names appear in the source text. No claim covers BroadcastChannel or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.locks.request(name, callback)`. A script can coordinate exclusive access across tabs of the same origin. The preview's safety argument depends on the draft existing only in the current page session.

Web Locks stays outside Slice 1. A future proposal must separately name which locks are allowed and how the session-only boundary remains in force. Do not treat the storage bans as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M305-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `navigator.locks` or `.locks`.
- Add an inert fixture that requests a lock without holding it.
- Keep a positive control that the existing storage bans remain in force.
- State that lexical checks do not cover BroadcastChannel or indirect paths.

M305-01 does not authorize checker or test edits, web locks, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.locks` absence.
- **INFERRED:** no locks-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, locks, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M305-01 remains owner-gated.

**Unit 305 result:** a distinct `navigator.locks` boundary is documented. Do not implement M305-01 without owner approval.
