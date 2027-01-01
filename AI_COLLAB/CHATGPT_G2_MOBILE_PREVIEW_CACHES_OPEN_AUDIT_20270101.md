# Unit 1039 — caches.open boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Cache API. `caches.open` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize cache access.

`caches.open` lets script create or open a named cache. That can store responses after static checks have passed. It is distinct from ordinary localStorage and from service-worker registration.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `caches.open` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `caches.open` or `caches` pattern. The checker bans certain storage. Those checks read the file text. They do not watch cache calls made later.
2. The test module has no caches.open fixture. Not a test run.
3. The preview script does not call `caches.open`.
4. `SECURITY.md` does not define a cache policy.

**VERIFIED:** no `caches.open` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `caches.open(...)` call in inline script is not covered by a cache prohibition. The existing storage bans can still fail if those names appear. No claim covers ordinary localStorage.

## Boundary and threat considerations

The relevant surface is `caches.open(name)`. A script can store and retrieve Response objects. The preview's safety argument depends on no persistent storage beyond the current page session.

Cache API stays outside Slice 1. A future proposal must separately name which caches may be opened and how the no-persistent-storage boundary remains in force. Do not treat localStorage as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1039-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `caches.open`.
- Add an inert fixture that checks for `caches` without opening a cache.
- Keep a positive control that the existing storage bans remain in force.
- State that lexical checks do not cover ordinary localStorage.

M1039-01 does not authorize checker or test edits, caches, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `caches.open` absence.
- **INFERRED:** no cache-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, cache, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1039-01 remains owner-gated.

**Unit 1039 result:** a distinct `caches.open` boundary is documented. Do not implement M1039-01 without owner approval.
