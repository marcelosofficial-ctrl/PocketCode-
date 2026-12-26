# Unit 433 — document.visibilityState boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `document.visibilityState`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a page-visibility check.

`document.visibilityState` is `visible`, `hidden`, or, in some cases, a prerender state. It tells script whether the page is the one on screen. That is distinct from U424 `document.hasFocus`, which is about keyboard focus, and from U416 `document.prerendering`. The `visibilitychange` event is a different name and is not this unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`visibilityState` was re-scanned across those bytes on 2026-12-25. `visibilitychange` was also absent in that scan and is not this unit. `document.hidden` was not this property.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `visibilityState` pattern.
2. The test module has no visibility-state fixture. Not a test run.
3. The preview does not read `visibilityState` and does not listen for `visibilitychange`.
4. `SECURITY.md` does not define a page-visibility policy.

**VERIFIED:** no `visibilityState` guard, fixture, preview read, or SECURITY policy was found. `visibilitychange` is also absent.

**INFERRED:** a future read of `document.visibilityState` is not covered by U424 or U416. No claim covers `document.hidden`, which was not this property, or indirect paths.

## Boundary and threat considerations

The relevant surface is the state string. Script can learn when the user switches apps or tabs and can pause or resume work. This preview has nothing that should run in the background. A visibility flag is not permission to detect that the user left, or to keep working while the page is hidden.

`visibilityState` stays outside Slice 1. A future proposal must separately name what may change when the state is `hidden`. Do not treat U424 as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M433-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `visibilityState`.
- Add an inert fixture that reads `document.visibilityState` and does not call `hasFocus` or read `prerendering`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `visibilitychange` or `document.hidden` unless those names are added, and do not cover indirect paths.

M433-01 does not authorize checker or test edits, visibility tracking, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `visibilityState` and `visibilitychange` absence.
- **INFERRED:** no visibilityState-specific direct guard. `document.hidden` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, visibility, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M433-01 remains owner-gated.

**Unit 433 result:** a distinct `document.visibilityState` boundary is documented. Do not implement M433-01 without owner approval.
