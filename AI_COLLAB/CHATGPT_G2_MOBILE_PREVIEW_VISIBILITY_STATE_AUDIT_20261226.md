# Unit 758 — visibilityState boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.visibilityState`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize visibility-state access.

`document.visibilityState` returns the visibility of the document ("visible", "hidden", etc.). It is distinct from U757 `hasFocus`. The preview does not read the visibility state.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.visibilityState` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `visibilityState` pattern.
2. The test module has no visibilityState fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `visibilityState` use.
4. `SECURITY.md` does not define a visibilityState policy.

**VERIFIED:** no `visibilityState` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.visibilityState` read is not covered by U757 or by existing bans. No claim covers the `visibilitychange` event as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.visibilityState`. Script can detect whether the document is currently visible. This preview does not read the visibility state. Reading the visibility state is not permission to detect user presence or to adapt behavior based on visibility.

`document.visibilityState` stays outside Slice 1. A future proposal must separately name the `visibilitychange` event and keep it distinct from `hasFocus`. Do not treat U757 as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M758-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `visibilityState`.
- Add an inert fixture that reads `document.visibilityState` and does not listen for `visibilitychange`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover the `visibilitychange` event or `hasFocus` unless those names are added, and do not cover indirect paths.

M758-01 does not authorize checker or test edits, visibility-state access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `visibilityState` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no visibilityState-specific direct guard. The `visibilitychange` event was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, visibility, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M758-01 remains owner-gated.

**Unit 758 result:** a distinct `visibilityState` boundary is documented. Do not implement M758-01 without owner approval.
