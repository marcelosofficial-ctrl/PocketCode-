# Unit 176 — mobile preview cookie-persistence guard audit

**Status:** DONE — source-pinned static-checker audit only  
**Date:** 2026-12-08  
**Branch / audited source HEAD:** `pocketcode-ai-workflow-director-research-2026-10-28` / `b3ffa15d96bb23b6f2afb0bcfae74bca8bbcfcf3`

## Scope and exact pins

This pass continues the G2 exact-head public-helper inventory. It examines the mobile preview static checker’s browser-persistence boundary and its focused mutation tests. No source or test changes are authorized by this audit.

- `scripts/check_mobile_prototype.py`: `c001976cca4e243d762e4fc3274d3f0cc6556890`
- `scripts/test_check_mobile_prototype.py`: `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6`
- `prototypes/mobile-runner/index.html`: `ea4715d92c53825e835a54dda21828206e8f2946`

## Verified source facts

1. `check_html()` extracts inline script blocks and applies `FORBIDDEN_SCRIPT` to those blocks. The list rejects multiple network, worker, dynamic-code, file-content, and browser-persistence surfaces, including `localStorage`, `sessionStorage`, `indexedDB` and service-worker references.
2. The forbidden-pattern list contains no `document.cookie` or Cookie Store API pattern. There is no separate cookie-specific check elsewhere in the checker.
3. The focused `test_rejects_browser_persistence` test injects `localStorage.setItem(...)`; it has no cookie-write counterpart.
4. The pinned preview HTML currently contains no cookie API reference. This is a checker-coverage gap, not evidence that the current page stores data in cookies.

## Finding — cookie writes are outside the persistence guard

**INFERRED static-checker gap:** an inline script mutation that adds a direct `document.cookie = ...` write or a `cookieStore.set(...)` call is not matched by the current `FORBIDDEN_SCRIPT` patterns. The remaining checks do not otherwise identify these APIs. On the inspected code path, such a mutation is therefore expected to evade the existing persistence regression guard; this expectation was reasoned from source and was **not executed**.

Both APIs can write browser cookies that outlive the page session. That conflicts with the preview’s explicit session-only promise and “Nothing is uploaded, saved for later, or executed” disclosure. The current HTML does not exercise either API.

## Bounded regression proposal

**M176-01 — owner-gated:** extend the browser-persistence checker coverage and its mutation tests to reject at least:

- direct `document.cookie = "name=value"` assignment in an inline script;
- `cookieStore.set(...)` in an inline script.

Keep the baseline fixture accepted and assert that each injected mutation produces a persistence-related checker error. The implementation should detect the write operations, not reject harmless prose outside scripts. If broader property-alias or computed-property forms are later in scope, inventory them separately rather than claiming this narrow matrix is exhaustive.

## Boundaries and verification

- Current HTML cookie API references: none (source inspection).
- Static checker/test behavior: source-inspected; no mutation fixture executed.
- Python tests, checker CLI, CI, browser, accessibility, device, runtime, provider and host: **NOT RUN**.
- No source, test, HTML, runtime, provider, storage, transport, origin or host edits.
- G2 implementation remains unauthorized. M176-01 is a proposal, not permission to implement it.
- Issue #1 remains OPEN with seven unchecked acceptance criteria; this audit does not establish an executable host/runtime adapter.

**Next:** Unit 177 — continue the exact-head public-helper inventory, avoiding duplication of M135–M176.
