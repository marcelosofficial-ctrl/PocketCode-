# Unit 1041 — FetchEvent boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the FetchEvent. `FetchEvent` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize fetch-event handling.

`addEventListener('fetch', ...)` lets a service worker intercept network requests. That can rewrite responses after static checks have passed. It is distinct from ordinary fetch.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `FetchEvent` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `FetchEvent` or `'fetch'` pattern specific to service workers. The checker bans fetch. Those checks read the file text. They do not watch fetch-event listeners made later.
2. The test module has no FetchEvent fixture. Not a test run.
3. The preview script does not listen for `fetch` events.
4. `SECURITY.md` does not define a fetch-event policy.

**VERIFIED:** no `FetchEvent` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `addEventListener('fetch', ...)` in a service worker is not covered by a fetch-event prohibition. The existing fetch ban can still fail if that name appears. No claim covers ordinary fetch.

## Boundary and threat considerations

The relevant surface is `event.respondWith`. A service worker can intercept and rewrite every network request. The preview's safety argument depends on no request interception beyond the current page.

FetchEvent stays outside Slice 1. A future proposal must separately name which requests may be intercepted and how the no-interception boundary remains in force. Do not treat the fetch ban as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1041-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `FetchEvent` or `respondWith`.
- Add an inert fixture that checks for `FetchEvent` without listening.
- Keep a positive control that the existing fetch ban remains in force.
- State that lexical checks do not cover ordinary fetch.

M1041-01 does not authorize checker or test edits, fetch events, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `FetchEvent` absence.
- **INFERRED:** no fetch-event-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, fetch event, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1041-01 remains owner-gated.

**Unit 1041 result:** a distinct `FetchEvent` boundary is documented. Do not implement M1041-01 without owner approval.
