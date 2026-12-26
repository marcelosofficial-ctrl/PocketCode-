# Unit 671 — history.pushState boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `history.pushState`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a history push.

`history.pushState(state, unused, url)` adds a session-history entry and can change the URL without a load. U654 covered `window.navigation`, which is the Navigation API. This method is `pushState`. The preview does not call it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`history.pushState` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `pushState` pattern.
2. The test module has no pushState fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `history.pushState` call.
4. `SECURITY.md` does not define a pushState policy.

**VERIFIED:** no `pushState` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `history.pushState` call is not covered by U654. No claim covers `history.replaceState` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `history.pushState`. Script can put the draft, or a token, into the history state object, and it can change the address bar. The back button then returns to that entry. This preview does not push history. A pushState call is not permission to store the draft in session history.

`history.pushState` stays outside Slice 1. A future proposal must separately name `replaceState`. Do not treat U654 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M671-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `pushState`.
- Add an inert fixture that calls `history.pushState` and does not read `window.navigation` or call `replaceState`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `replaceState` unless that name is added, and do not cover indirect paths.

M671-01 does not authorize checker or test edits, history changes, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `pushState` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no pushState-specific direct guard. `replaceState` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, history, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M671-01 remains owner-gated.

**Unit 671 result:** a distinct `history.pushState` boundary is documented. Do not implement M671-01 without owner approval.
