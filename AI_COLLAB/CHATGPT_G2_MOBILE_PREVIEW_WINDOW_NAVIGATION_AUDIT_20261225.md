# Unit 654 — window.navigation boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `window.navigation`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize the Navigation API.

`window.navigation` can list entries, navigate, and intercept navigations. `history.pushState` was not this object. The preview does not use `window.navigation`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.navigation` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `window.navigation` pattern.
2. The test module has no window.navigation fixture. Not a test run.
3. The preview does not read `window.navigation` or call `navigation.navigate`.
4. `SECURITY.md` does not define a Navigation API policy.

**VERIFIED:** no `window.navigation` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.navigation` use is not covered by a `history.pushState` check that does not exist in these bytes. No claim covers `history.pushState` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.navigation`. The object can see session history entries and can intercept a navigation so the page stays put while script reads the new URL. This preview does not use it. The Navigation API is not permission to inspect or intercept navigations.

`window.navigation` stays outside Slice 1. A future proposal must separately name `history.pushState`. Do not treat `location.assign` as this object.

Upstream specification and browser support were **NOT RESEARCHED**.

## M654-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `window.navigation`.
- Add an inert fixture that reads `window.navigation` and does not call `history.pushState`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `history.pushState` unless that name is added, and do not cover indirect paths.

M654-01 does not authorize checker or test edits, navigation, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `window.navigation` absence.
- **INFERRED:** no window.navigation-specific direct guard. `history.pushState` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, navigation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M654-01 remains owner-gated.

**Unit 654 result:** a distinct `window.navigation` boundary is documented. Do not implement M654-01 without owner approval.
