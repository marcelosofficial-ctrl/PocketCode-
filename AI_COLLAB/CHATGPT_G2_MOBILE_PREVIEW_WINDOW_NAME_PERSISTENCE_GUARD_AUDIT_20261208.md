# Unit 178 — mobile preview window.name persistence guard audit

**Status:** DONE — exact-head source/test audit only  
**Date:** 2026-12-08  
**Branch / audited source HEAD:** `pocketcode-ai-workflow-director-research-2026-10-28` / `f6fb9794951238408075cdc236c395d1412bf751`

## Scope and exact pins

This pass continues the mobile-preview static-checker inventory. It examines a same-browsing-context persistence surface distinct from the cookie, CacheStorage and OPFS APIs audited in Units 176–177. No G2 source or test edits are authorized.

- `scripts/check_mobile_prototype.py`: `c001976cca4e243d762e4fc3274d3f0cc6556890`
- `scripts/test_check_mobile_prototype.py`: `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6`
- `prototypes/mobile-runner/index.html`: `ea4715d92c53825e835a54dda21828206e8f2946`

## Verified source facts

1. `FORBIDDEN_SCRIPT` is applied to concatenated inline script blocks. It covers network APIs, workers, dynamic code, IndexedDB, local/session storage and service workers; it does not include `window.name` or a corresponding same-context name-property pattern.
2. The focused `test_rejects_browser_persistence` fixture injects `localStorage.setItem(...)`; no `window.name` mutation counterpart appears in the pinned test file.
3. The pinned preview HTML contains no `window.name` reference or assignment. This is a checker-coverage gap, not evidence the current preview persists data this way.
4. The page says the draft stays in the page session and nothing is saved for later. A same-origin reload retains the browsing context's `window.name` value; code could use it as a string store that survives reload, unlike the current in-memory `selected` array.

## Finding — browsing-context name is outside the persistence guard

**INFERRED static-checker gap:** an inline-script mutation that assigns draft or selected-file metadata to `window.name` is not matched by the current persistence patterns. `window.name` is associated with the browsing context and can remain available across same-origin reloads. This does not claim identical cross-origin behavior across browsers; modern browsers may clear the value on cross-site navigation. The relevant threat to this preview's stated boundary is same-context reload persistence.

## Bounded regression proposal

**M178-01 — owner-gated:** add one mutation fixture that injects a direct `window.name = ...` write into an inline script and assert the existing persistence-related checker error. Keep the unmodified baseline accepted. If later coverage includes equivalent bare-global `name` writes or indirect aliases, specify and test those separately; this one fixture does not exhaust every alias or persistence mechanism.

## Boundaries and verification

- Current preview `window.name` references: none (source inspection).
- Checker/test behavior: source-inspected; mutation fixture not executed.
- Python tests, checker CLI, CI, browser, accessibility, device, runtime, provider and host: **NOT RUN**.
- No source, test, HTML, runtime, provider, storage, transport, origin or host edits.
- G2 implementation remains unauthorized. M178-01 is a proposal, not permission to implement it.
- Issue #1 remains OPEN with seven unchecked acceptance criteria; this audit does not establish an executable host/runtime adapter.

**Next:** Unit 179 — continue the exact-head public-helper inventory without duplicating M135–M178.
