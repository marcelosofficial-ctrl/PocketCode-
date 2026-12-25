# Unit 306 — navigator.storage boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Storage Manager API. `navigator.storage` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize storage-manager access.

`navigator.storage.estimate` and `persist` let script query or request persistent storage. That can open a persistence path after static checks have passed. It is distinct from the existing bans on `localStorage`, `sessionStorage`, and `indexedDB`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `navigator.storage` was re-scanned on 2026-12-25 and remains absent. The existing storage bans do not cover this API.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `navigator.storage` or `.storage` pattern. The checker bans direct storage APIs. Those checks read the file text. They do not watch storage-manager calls made later.
2. The test module has no navigator.storage fixture. Not a test run.
3. The preview script does not access `navigator.storage`.
4. `SECURITY.md` does not define a storage-manager policy.

**VERIFIED:** no `navigator.storage` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.storage.estimate()` call in inline script is not covered by a storage-manager prohibition. The existing storage bans can still fail if those names appear in the source text. No claim covers the Cache API or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.storage.estimate` and `persist`. A script can request persistent storage that outlives the page session. The preview's safety argument depends on the draft existing only in the current page session.

Storage Manager stays outside Slice 1. A future proposal must separately name which storage-manager operations are allowed and how the session-only boundary remains in force. Do not treat the localStorage ban as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M306-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `navigator.storage`.
- Add an inert fixture that calls `estimate` without requesting persist.
- Keep a positive control that the existing storage bans remain in force.
- State that lexical checks do not cover the Cache API or indirect paths.

M306-01 does not authorize checker or test edits, storage manager, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.storage` absence.
- **INFERRED:** no storage-manager-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, storage, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M306-01 remains owner-gated.

**Unit 306 result:** a distinct `navigator.storage` boundary is documented. Do not implement M306-01 without owner approval.
