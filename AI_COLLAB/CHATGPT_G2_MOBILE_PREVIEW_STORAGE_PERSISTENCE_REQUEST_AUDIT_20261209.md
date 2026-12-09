# Unit 203 — mobile preview StorageManager persistence-request audit

**Status:** DONE — exact-head static source/test inventory only  
**Date:** 2026-12-09  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `e3b4a5ea7e4e2886b9f270f3f78e61a48d840a01`

## Scope

This pass examines the browser `StorageManager.persist()` request, a persistence-control API distinct from the storage mechanisms inventoried in U176–U178 and U180. U177 covered CacheStorage and OPFS directory access; this audit does not repeat those APIs. The question is whether a future inline script could ask the browser to grant the origin persistent-storage treatment while evading the current preview checker.

## Exact source pins

| File | Blob SHA |
|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` |

## Verified observations

1. `check_html()` applies `FORBIDDEN_SCRIPT` to extracted inline script blocks. Its persistence entries include `indexedDB`, `localStorage`, `sessionStorage` and the `serviceWorker` substring; there is no `StorageManager`, `navigator.storage.persist(` or generic storage-manager request pattern.
2. The focused test suite has 252 statically counted `test_*` methods. Its dedicated `test_rejects_browser_persistence` mutation injects `localStorage.setItem(...)`; no test references `navigator.storage.persist()` or `StorageManager.persist()`. The separate `persistInventory` text is a local test-helper name, not the browser API.
3. The current preview contains no `navigator.storage`, `StorageManager` or `persist()` reference. Its disclosure explicitly says no persistence is produced and reload discards the draft.
4. The prior U177 audit established that `navigator.storage.getDirectory()` is not covered; this audit is distinct: `StorageManager.persist()` requests persistent-storage treatment for the origin and does not itself create or write stored data. Whether a browser grants the request is user-agent controlled. The companion `persisted()` query is read-only and is not treated here as a persistence write.

This is a checker-coverage gap against the preview's no-persistence contract, not evidence that the current page requests persistent storage or saves user data.

## M203-01 — bounded, owner-gated proposal

If the preview contract prohibits requests for persistent-storage treatment, add one inert inline-script mutation fixture containing `navigator.storage.persist()` and assert that the checker rejects it with a persistence-related error. Keep the unmodified preview as the positive control. Do not reject the read-only `navigator.storage.persisted()` query on the strength of this audit alone; decide separately whether even storage-state inspection is outside the desired static-preview contract.

Do not call the API, prompt the browser, write storage, or create a browser context while testing. Keep this as a narrow API-specific regression, not a claim that all storage persistence mechanisms are covered. If the checker grammar later includes aliases or computed-property forms, inventory those separately.

**Owner gate:** this is a checker/test proposal only. It does not authorize G2 implementation or any runtime, origin, browser-storage or host architecture decision.

## Evidence and limits

- **VERIFIED:** exact branch/source pins; checker pattern inventory; focused test-method count and existing persistence fixture; no StorageManager/persist API reference in current preview.
- **INFERRED:** an inline `navigator.storage.persist()` call is not matched by the present persistence patterns and could request persistent-storage treatment if allowed by the browser.
- **NOT RUN:** checker, Python tests, CI, browser, storage permission prompt/grant, persistence behavior, device, runtime, provider or host validation.
- **UNCHANGED:** no checker/test/preview/SECURITY/runtime/provider/storage/transport/origin/host edits; no owner decision, spend or external action.
- Issue #1 remains OPEN with seven unchecked acceptance criteria; WP-09 remains BLOCKED; G2 implementation remains unauthorized.

**Unit 203 result:** recorded a distinct StorageManager persistence-request coverage gap. M203-01 remains owner-gated. Next: Unit 204, refresh the live queue and inspect a distinct unreviewed boundary.
