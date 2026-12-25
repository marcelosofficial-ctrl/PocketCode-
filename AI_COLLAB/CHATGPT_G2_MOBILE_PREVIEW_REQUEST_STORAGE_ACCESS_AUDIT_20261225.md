# Unit 288 — requestStorageAccess boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not request storage access. `requestStorageAccess` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize storage-access requests.

`document.requestStorageAccess` lets script ask for access to unpartitioned cookies or storage in a third-party context. That can open a persistence path after the static checks have passed. It is distinct from the existing bans on `localStorage`, `sessionStorage`, and `indexedDB`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `requestStorageAccess` was re-scanned on 2026-12-25 and remains absent. The existing `localStorage` / `sessionStorage` / `indexedDB` bans do not cover this API.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `requestStorageAccess` pattern. The checker bans direct storage APIs. Those checks read the file text. They do not watch access requests made later.
2. The test module has no request-storage-access fixture. Not a test run.
3. The preview script does not call `document.requestStorageAccess`.
4. `SECURITY.md` does not define a storage-access-request policy.

**VERIFIED:** no `requestStorageAccess` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.requestStorageAccess()` call in inline script is not covered by a storage-access prohibition. The existing storage bans can still fail if those names appear in the source text. No claim covers the partitioned-storage APIs or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.requestStorageAccess()`. A script can request access and, if granted, later use cookies or storage that the static bans do not name. The preview's safety argument depends on no persistence of the draft or file metadata beyond the current page session.

Storage-access requests stay outside Slice 1. A future proposal must separately name which access is allowed and how the session-only boundary remains in force. Do not treat the `localStorage` ban as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M288-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `requestStorageAccess`.
- Add an inert fixture that calls `document.requestStorageAccess` without using storage.
- Keep a positive control that the existing storage bans remain in force.
- State that lexical checks do not cover partitioned storage or indirect paths.

M288-01 does not authorize checker or test edits, storage access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `requestStorageAccess` absence.
- **INFERRED:** no storage-access-request-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, storage, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M288-01 remains owner-gated.

**Unit 288 result:** a distinct `requestStorageAccess` boundary is documented. Do not implement M288-01 without owner approval.
