# Unit 394 — Periodic Background Sync boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use Periodic Background Sync. `periodicSync`, `SyncManager`, and `BackgroundSync` are absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a background sync registration.

Periodic Background Sync asks the browser to wake a service worker on a repeating interval. The checker already forbids `serviceWorker`. That ban does not match the name `periodicSync`. A script that only names `periodicSync` is a different surface from the service-worker spelling.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

The three names above were re-scanned across those bytes on 2026-12-25. The checker still contains a `serviceWorker` pattern.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `periodicSync` pattern. It does forbid `serviceWorker`.
2. The test module has no periodic-sync fixture for `register`, `getTags`, or `unregister`. Not a test run.
3. The preview does not register a sync tag. It has no service worker.
4. `SECURITY.md` does not define a background-sync policy.

**VERIFIED:** no periodic-sync guard, fixture, preview use, or SECURITY policy was found. The service-worker ban is a different rule.

**INFERRED:** a future call that contains `periodicSync` but not `serviceWorker` is not covered by the service-worker ban. A normal registration that also spells `serviceWorker` can still trip that ban. No claim covers one-shot `sync.register` as its own unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `registration.periodicSync.register(tag, {minInterval})`. The browser may later start the service worker without the page being open. That worker could then read stored draft data. This preview stores nothing past the page and has no worker. A browser interval is not permission to wake later and process the draft.

Periodic Background Sync stays outside Slice 1. A future proposal must separately name the tag, the interval, and what the worker may read. Do not treat the `serviceWorker` ban as this coverage.

Upstream specification and browser support were **NOT RESEARCHED**.

## M394-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `periodicSync` that does not depend on the `serviceWorker` spelling.
- Add an inert fixture that uses the periodic-sync name and does not contain `serviceWorker`.
- Keep the existing service-worker ban.
- State that lexical checks do not cover indirect paths.

M394-01 does not authorize checker or test edits, background sync, a service worker, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `periodicSync`, `SyncManager`, and `BackgroundSync` absence; `serviceWorker` ban exists.
- **INFERRED:** no periodic-sync-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, sync, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M394-01 remains owner-gated.

**Unit 394 result:** a distinct Periodic Background Sync boundary is documented. Do not implement M394-01 without owner approval.
