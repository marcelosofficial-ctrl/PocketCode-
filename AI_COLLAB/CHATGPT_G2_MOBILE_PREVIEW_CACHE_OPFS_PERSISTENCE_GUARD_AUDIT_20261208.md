# Unit 177 — mobile preview CacheStorage and OPFS persistence guard audit

**Status:** DONE — source-pinned static-checker audit only  
**Date:** 2026-12-08  
**Branch / audited source HEAD:** `pocketcode-ai-workflow-director-research-2026-10-28` / `624b75e6a42209764e73b795c3a4a986a43bc98c`

## Scope and exact pins

This pass continues the G2 exact-head mobile-preview checker inventory, distinct from Unit 176's cookie API review. No G2 source or test edits are authorized.

- `scripts/check_mobile_prototype.py`: `c001976cca4e243d762e4fc3274d3f0cc6556890`
- `scripts/test_check_mobile_prototype.py`: `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6`
- `prototypes/mobile-runner/index.html`: `ea4715d92c53825e835a54dda21828206e8f2946`

## Verified source facts

1. `check_html()` applies `FORBIDDEN_SCRIPT` to inline script blocks. Existing persistence-related entries include `indexedDB`, `localStorage`, `sessionStorage` and `serviceWorker`.
2. The pattern set has no Cache API / CacheStorage check and no `navigator.storage.getDirectory()` / Origin Private File System (OPFS) check.
3. The focused `test_rejects_browser_persistence` mutation injects `localStorage.setItem(...)` only; it has no CacheStorage or OPFS mutation counterpart.
4. The pinned preview HTML contains no `caches`, CacheStorage or `navigator.storage.getDirectory` references. This is a checker-coverage gap, not evidence of active caching or OPFS writes.

## Finding — two persistent browser-storage surfaces are outside the guard

**INFERRED static-checker gap:** inline-script mutations using `caches.open(...)` (CacheStorage) or `navigator.storage.getDirectory()` (OPFS) are not matched by the current persistence patterns. CacheStorage can store request/response data for later retrieval, while OPFS exposes origin-private file storage; both can outlive the current page session. The existing source inspection did not execute either mutation, and current preview HTML does not use these APIs.

This matters because the preview explicitly promises that nothing is saved for later and that source/selected-file metadata exist only in the current page session.

## Bounded regression proposal

**M177-01 — owner-gated:** add focused mutation fixtures that inject:
- `caches.open("pocketcode-preview")` into an inline script;
- `navigator.storage.getDirectory()` into an inline script.

Each mutation should trigger the existing persistence-related checker error while the unmodified baseline fixture remains accepted. Scope this proposal to these concrete API forms; do not claim exhaustive coverage of aliases, computed properties, indirect references or every browser persistence API.

## Boundaries and verification

- Current preview references to CacheStorage/OPFS: none (source inspection).
- Checker/test behavior: source-inspected; mutation fixtures not executed.
- Python tests, checker CLI, CI, browser, accessibility, device, runtime, provider and host: **NOT RUN**.
- No source, test, HTML, runtime, provider, storage, transport, origin or host edits.
- G2 implementation remains unauthorized. M177-01 is a proposal, not permission to implement it.
- Issue #1 remains OPEN with seven unchecked acceptance criteria; this audit does not establish an executable host/runtime adapter.

**Next:** Unit 178 — continue the exact-head public-helper inventory, avoiding duplication of M135–M177.
