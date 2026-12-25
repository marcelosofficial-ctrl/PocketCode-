# Unit 323 — caches (Cache API) boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `06c693ffba8bc44dd64bfdc405973ebd170626a7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Cache API. `caches` (or `window.caches`) is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize cache storage.

`caches.open` lets script open named caches and store/retrieve responses. That can persist data after static checks have passed. It is distinct from ordinary localStorage bans and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `caches` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `caches` or `CacheStorage` pattern. The checker bans localStorage/sessionStorage. Those checks read the file text. They do not watch cache operations made later.
2. The test module has no caches fixture. Not a test run.
3. The preview script does not access `caches` or `window.caches`.
4. `SECURITY.md` does not define a Cache API policy.

**VERIFIED:** no `caches` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `caches.open(...)` call in inline script is not covered by a Cache API prohibition. Existing storage bans do not cover this. No claim covers other persistence paths.

## Boundary and threat considerations

The relevant surface is `caches` / `CacheStorage.open` and subsequent put/match. A script can store responses persistently. The preview's safety argument depends on no unexpected persistence beyond the current page session.

Cache API stays outside Slice 1. A future proposal must separately name which caches may be used and how the no-telemetry boundary remains in force. Do not treat localStorage bans as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M323-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `caches` or `CacheStorage`.
- Add an inert fixture that checks for `caches.open` without opening a cache.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other persistence APIs or indirect paths.

M323-01 does not authorize checker or test edits, cache storage, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `caches` absence.
- **INFERRED:** no Cache-API-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, caches, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M323-01 remains owner-gated.

**Unit 323 result:** a distinct `caches` boundary is documented. Do not implement M323-01 without owner approval.
