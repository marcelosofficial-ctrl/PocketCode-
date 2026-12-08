# Unit 180 — mobile preview session-history state persistence guard audit

**Status:** DONE — exact-head static-checker/source audit only  
**Date:** 2026-12-08  
**Branch / audited source HEAD:** `pocketcode-ai-workflow-director-research-2026-10-28` / `6d3b0b7066924fa33a09733153f93d66dced204d`

## Scope and exact pins

This pass continues the G2 public-helper inventory with a browser session-history persistence surface, distinct from the cookie, CacheStorage/OPFS and `window.name` cases in Units 176–178. No G2 implementation authorization is present.

- `scripts/check_mobile_prototype.py`: `c001976cca4e243d762e4fc3274d3f0cc6556890`
- `scripts/test_check_mobile_prototype.py`: `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6`
- `prototypes/mobile-runner/index.html`: `ea4715d92c53825e835a54dda21828206e8f2946`

## Verified source facts

1. `check_html()` extracts inline script blocks and applies `FORBIDDEN_SCRIPT` to them. The pattern set rejects selected persistence, network, worker, dynamic-code and file-content APIs.
2. The pattern set contains no `history.pushState`, `history.replaceState`, or general History API state pattern. No separate History API persistence check appears in the inspected checker.
3. The focused `test_rejects_browser_persistence` mutation injects `localStorage.setItem(...)`; it does not inject either History API state-writing method.
4. The pinned preview HTML contains no `history.pushState` or `history.replaceState` reference. This is a static-checker coverage gap, not evidence that the current preview stores draft or inventory data in session history.

## Finding — session-history state writes are outside the persistence guard

**VERIFIED checker-coverage gap:** an inline-script mutation that calls `history.pushState(state, ...)` or `history.replaceState(state, ...)` is not matched by the current forbidden patterns. Both APIs can associate structured-clone state with a session-history entry, and that state is accessible through `history.state` when the entry is revisited. A future page mutation could therefore retain draft text or selected-file metadata in the browsing context's session history, contrary to the preview's page-memory-only disclosure. This finding concerns session-history state, not durable cross-session storage.

The current HTML does not use these APIs. The expected mutation evasion is derived from the exact checker patterns and test fixture; it was not executed.

## Bounded regression proposal

**M180-01 — owner-gated:** add two focused mutation cases to the existing browser-persistence checker test:

- Inject `history.pushState({draft: "example"}, "", location.href)` into an inline script.
- Inject `history.replaceState({draft: "example"}, "", location.href)` into an inline script.

Each should trigger the existing forbidden persistence/network/worker/dynamic-code checker error, while the unmodified baseline fixture remains accepted. Keep detection scoped to inline script code and these state-writing APIs; do not claim coverage of every session-history, URL, alias or computed-property technique.

## Boundaries and verification

- Current preview History API state writes: none (exact source inspection).
- Checker/test behavior: source-inspected; no mutation fixture executed.
- Python tests, checker CLI, CI, browser, accessibility, device, runtime, provider, integration and host: **NOT RUN**.
- No source, test, HTML, runtime, provider, storage, transport, origin or host edits.
- G2 implementation remains unauthorized. M180-01 is a proposal, not permission to implement it.
- Issue #1 remains OPEN with seven unchecked acceptance criteria and zero comments; this audit does not establish an executable host/runtime adapter.

**Next:** Unit 181 — refresh the exact-head queue and continue the public-helper inventory without duplicating M135–M180.
