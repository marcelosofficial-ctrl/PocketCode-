# Unit 202 — mobile preview worker-constructor guard audit

**Status:** DONE — exact-head static source/test inventory only  
**Date:** 2026-12-09  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `c0430bca391b5e5cbe58cf2f6ca4b7e45dfeeb99`

## Scope

This pass examines indirect construction of dedicated and shared Web Workers in the mobile-preview inline script. It is narrower than U176–U196's browser API-family inventory and distinct from U197's four computed-property invocation examples and U198's function-alias examples: the current checker has explicit constructor-call patterns for `Worker(` and `SharedWorker(`, but does not match every way those constructor references can be obtained or invoked.

## Exact source pins

| File | Blob SHA |
|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` |

## Verified observations

1. `FORBIDDEN_SCRIPT` includes `\\bWorker\\s*\\(` and `\\bSharedWorker\\s*\\(`, alongside `importScripts`, dynamic `import(`, and other network/worker restrictions. `check_html()` applies these patterns to extracted inline-script text with case-insensitive matching.
2. The worker patterns require the identifier to be followed by an opening parenthesis. They do not perform constructor-reference/data-flow analysis. For example, these source shapes do not contain the matched `Worker(` or `SharedWorker(` token sequence:
   - `const Spawn = Worker; new Spawn("/worker.js");`
   - `new window["Worker"]("/worker.js");`
   - `Reflect.construct(Worker, ["/worker.js"]);`
   Equivalent shapes exist for `SharedWorker`.
3. The focused test file has 252 statically counted `test_*` methods and contains no `Worker` or `SharedWorker` fixture/reference. There is no dedicated positive/negative constructor-shape matrix.
4. The current preview contains no `Worker`, `SharedWorker`, `importScripts`, or `Reflect.construct` reference. Its current script remains local and the Run control remains disabled.
5. This is a static checker-coverage gap, not evidence of current worker creation or network activity. A worker can execute a separate script context and may perform network operations subject to browser policy; no worker is created by the current preview.

## M202-01 — bounded, owner-gated proposal

If worker construction remains prohibited by the preview contract, add inert mutation fixtures for:
- Direct aliases of `Worker` and `SharedWorker` assigned to local identifiers and invoked with `new`.
- Literal computed global properties such as `window["Worker"]` and `globalThis["SharedWorker"]`.
- `Reflect.construct(Worker, ...)` and its shared-worker counterpart.
- Parenthesized constructor references only if included in the checker’s explicitly declared static grammar.

Each fixture should be a string mutation only; do not instantiate a worker, load a script, create a browser context, or make a request. Keep the unmodified preview as a positive control. If regexes cannot safely cover these forms, document the bounded grammar or seek an owner decision on a parser strategy rather than claiming comprehensive JavaScript mediation.

**Owner gate:** this is a checker/test proposal only. It does not authorize G2 implementation or any runtime/worker architecture decision.

## Evidence and limits

- **VERIFIED:** exact branch/source pins; direct constructor regex shapes; absence of worker references in the focused tests and current preview; static test-method count.
- **INFERRED:** alias, computed-property and `Reflect.construct` forms can evade the current worker constructor patterns.
- **NOT RUN:** checker, Python tests, CI, JavaScript parser, browser, request delivery, device, runtime, provider, storage or host validation.
- **UNCHANGED:** no checker/test/preview/SECURITY/runtime/provider/storage/transport/origin/host edits; no owner decision, spend or external action.
- Issue #1 remains OPEN with seven unchecked acceptance criteria; WP-09 remains BLOCKED; G2 implementation remains unauthorized.

**Unit 202 result:** recorded a distinct worker-constructor syntax/data-flow coverage gap. M202-01 remains owner-gated. Next: Unit 203, refresh the live queue and inspect a distinct unreviewed boundary.
