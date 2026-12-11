# Unit 228 — Web Locks API audit

**Date:** 2026-12-11  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `ffb38e69e0f5f89b0b1f34e66b13db5bc3a55247`  
**Scope:** direct Web Locks API access through `navigator.locks`, including lock requests and lock-state queries. Static repository review only; no lock request, callback, cross-tab coordination, worker, or browser behavior was invoked.

## Scope and separation

This audit examines the browser's same-origin coordination surface:
- `navigator.locks.request(name, callback, options)`, including shared/exclusive modes, availability/steal options and abort signals;
- the callback-held lock lifecycle and promise-based release behavior;
- `navigator.locks.query()` visibility into held and pending lock state.

This is distinct from U196/U211 cross-context message sending/receiving, U176–U180 persistence and session-state surfaces, and U202 worker construction. Messaging exchanges data; Web Locks coordinates access to named resources among same-origin execution contexts. It is not a persistent data store, authentication mechanism, network API or isolation boundary.

Out of scope: IndexedDB/Web Storage/CacheStorage locking behavior, BroadcastChannel/postMessage, SharedArrayBuffer/Atomics, storage-engine implementation details, alias/computed/indirect invocation forms handled by separate syntax audits, and actual multi-tab/worker contention tests.

## Exact repository source pins

All files were fetched from the active branch, which compared identical to reviewed HEAD `ffb38e69e0f5f89b0b1f34e66b13db5bc3a55247`:

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | 812 lines; no Web Locks token or dedicated predicate |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 1,431 lines; no Web Locks-specific fixture or token |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224 lines; no Web Locks API use |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | 36 lines; no explicit Web Locks policy |

The checker’s `FORBIDDEN_SCRIPT` tuple covers a finite set of network, persistence, worker, dynamic-code, clipboard-read, file-read and DOM-injection surfaces. It contains no `navigator.locks`, `LockManager`, `Lock`, or `request()`-specific predicate. The focused test module and preview contain no scoped Web Locks identifier. The security checklist does not explicitly state whether same-origin lock coordination is permitted in the intake-only preview.

## Finding — Web Locks coordination is not explicitly guarded

**VERIFIED:** the pinned checker has no dedicated Web Locks predicate; the focused test module has no Web Locks fixture; the current preview does not use the API; and `SECURITY.md` has no explicit Web Locks policy.

**INFERRED:** direct inline-script use of `navigator.locks.request()` or `navigator.locks.query()` is not rejected by a Web-Locks-specific checker rule. This is a static coverage gap, not evidence that the current preview acquires locks or suffers a demonstrated availability issue.

Web Locks lets same-origin contexts coordinate work by requesting named locks. A granted lock is associated with the request callback; the lock is released when the callback's returned promise settles. A callback that never settles can retain a lock indefinitely, delaying other same-origin contexts that request the same name. Shared/exclusive modes and optional acquisition behavior change contention semantics. This creates an availability and coordination surface: accidental long-held locks can stall cooperating tabs or workers, and untrusted same-origin code could interfere with application coordination if it shares lock names.

The API's origin scoping limits the coordination domain, but it does not make the API a sandbox or a privilege boundary. A lock is cooperative: it only coordinates participants that use the same locking convention, and it does not prevent unrelated code from accessing the underlying data. Lock names are application-defined identifiers, not secrets or authorization tokens. A successful lock request proves neither durable state nor execution isolation.

The preview currently has no execution service, worker topology or multi-context contract. Therefore no lock name, cross-context behavior, persistence effect or runtime security property should be inferred from this audit. Static absence in the inspected HTML does not establish deployed-origin behavior.

## M228-01 — bounded regression proposal (owner-gated)

If Slice 1 is intended to exclude cross-context coordination primitives, consider inert source-only mutation fixtures for:
1. direct `navigator.locks.request(...)` calls;
2. direct `navigator.locks.query()` calls;
3. representative callback/options syntax, without executing the callback or acquiring a lock;
4. positive controls for ordinary prose containing “lock”, unrelated DOM identifiers, and existing explicit paste/file-inventory behavior.

Keep fixtures as strings passed to the static checker. Do not call the API, create tabs/workers, induce contention, hold a lock, or test denial-of-service behavior. Keep the predicate narrow; do not ban generic identifiers such as `lock` or every method named `request`.

**Owner gate:** M228-01 is a proposal only. It does not authorize checker/test edits or runs, browser automation, cross-tab/worker experiments, deployment changes, new runtime/provider/host/storage/transport/origin decisions, account creation, spend or external submission.

## Evidence and limits

- **VERIFIED:** active branch name; branch comparison identical to reviewed HEAD; exact checker/test/preview/SECURITY blob pins; no scoped Web Locks use or dedicated guard/fixture.
- **INFERRED:** direct `navigator.locks` calls are outside explicit Web-Locks-specific checker coverage.
- **UNKNOWN:** deployed browser support, effective origin/context, any future same-origin lock naming convention, worker topology, contention behavior and impact on other tabs.
- **NOT RUN:** checker, Python tests, CI, browser, multi-tab, worker or lock-contention validation.
- **UNCHANGED:** no source, test, preview, SECURITY or deployment edits; no execution service, account, provider workload, spend or external submission.
- **OWNER GATE:** M228-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 228 result:** Web Locks is absent from the current intake preview but has no dedicated checker/test guard. Next: Unit 229 — refresh the live queue and inspect a distinct, unreviewed boundary.

## Public technical references

- MDN, [Web Locks API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Locks_API) — same-origin coordination model and API surface.
- MDN, [LockManager.request()](https://developer.mozilla.org/en-US/docs/Web/API/LockManager/request) — request callback, options and release lifecycle.
- MDN, [LockManager.query()](https://developer.mozilla.org/en-US/docs/Web/API/LockManager/query) — held and pending lock-state query.
- W3C, [Web Locks API](https://www.w3.org/TR/web-locks/) — specification and security/privacy considerations.
