# Unit 498 — sendBeacon boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `sendBeacon`. `navigator.sendBeacon` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a beacon.

`navigator.sendBeacon(url, data)` sends a small POST and does not wait for the response. It is often used while a page is closing. The checker forbids `\bfetch\s*\(`. That pattern does not spell `sendBeacon`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.sendBeacon` was re-scanned across those bytes on 2026-12-26. The checker contains a `fetch(` pattern.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `sendBeacon` pattern. It does forbid `\bfetch\s*\(`.
2. The test module has no sendBeacon fixture. Not a test run.
3. The preview does not send a beacon.
4. `SECURITY.md` does not define a beacon policy.

**VERIFIED:** no `sendBeacon` guard, fixture, preview call, or SECURITY policy was found. The fetch ban is a different rule.

**INFERRED:** a future `navigator.sendBeacon(url, draft)` call is not covered by the `fetch(` pattern. No claim covers `XMLHttpRequest`, which is a different client if that ban already exists, or indirect paths.

## Boundary and threat considerations

The relevant surface is `sendBeacon`. The body can be the draft. The call can run as the page hides, so the user may not see a send step. The browser does not return the response to the page. This preview does not transmit the draft. A beacon is not permission to POST it.

`sendBeacon` stays outside Slice 1. A future proposal must separately name the URL and the body. Do not treat the `fetch(` ban as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M498-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `sendBeacon` that does not rely on `fetch(`.
- Add an inert fixture that calls `navigator.sendBeacon` and does not call `fetch(`.
- Keep the existing fetch ban.
- State that lexical checks do not cover other HTTP clients unless those names are added, and do not cover indirect paths.

M498-01 does not authorize checker or test edits, beacons, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `sendBeacon` absence; `fetch(` ban exists.
- **INFERRED:** no sendBeacon-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, network, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M498-01 remains owner-gated.

**Unit 498 result:** a distinct `sendBeacon` boundary is documented. Do not implement M498-01 without owner approval.
