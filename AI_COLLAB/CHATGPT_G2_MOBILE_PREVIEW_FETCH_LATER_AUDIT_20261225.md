# Unit 665 — fetchLater boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `fetchLater`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a deferred fetch.

`fetchLater(url, options)` queues a request that the browser may send later, including after the page is closed. `fetch` was not this function. `sendBeacon` was not this function. The preview does not call `fetchLater`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`fetchLater` was re-scanned across those bytes on 2026-12-26. The checker forbids `fetch`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `fetchLater` pattern. It does forbid `fetch`.
2. The test module has no fetchLater fixture. Not a test run.
3. The preview does not call `fetchLater`.
4. `SECURITY.md` does not define a fetchLater policy.

**VERIFIED:** no `fetchLater` guard, fixture, preview call, or SECURITY policy was found. The `fetch` ban exists and does not spell `fetchLater`.

**INFERRED:** a future `fetchLater` call is not covered by the `fetch` ban. No claim covers `sendBeacon` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `fetchLater`. The draft can be queued and sent after the user leaves the page. This preview does not queue a request. A deferred fetch is not permission to send the draft later.

`fetchLater` stays outside Slice 1. A future proposal must separately name `sendBeacon`. Do not treat the `fetch` ban as this function.

Upstream specification and browser support were **NOT RESEARCHED**.

## M665-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `fetchLater`.
- Add an inert fixture that calls `fetchLater` and does not call `fetch` or `sendBeacon`.
- Keep the existing `fetch` ban.
- State that lexical checks do not cover `sendBeacon` unless that name is added, and do not cover indirect paths.

M665-01 does not authorize checker or test edits, deferred fetches, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `fetchLater` absence; the `fetch` ban exists.
- **INFERRED:** no fetchLater-specific direct guard. `sendBeacon` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, network, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M665-01 remains owner-gated.

**Unit 665 result:** a distinct `fetchLater` boundary is documented. Do not implement M665-01 without owner approval.
