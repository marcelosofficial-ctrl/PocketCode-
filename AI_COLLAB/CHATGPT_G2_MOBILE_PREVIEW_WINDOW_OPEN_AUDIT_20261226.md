# Unit 731 — window.open boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `window.open`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize window opening.

`window.open(url, target, features)` opens a new browsing context. The checker's location units do not match this method. The preview does not open windows.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.open` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `window.open` pattern.
2. The test module has no window.open fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `window.open` use.
4. `SECURITY.md` does not define a window.open policy.

**VERIFIED:** no `window.open` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.open(...)` call is not covered by the location units. No claim covers other window methods as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.open`. Script can open a new context that could navigate with the draft. This preview does not open windows. Opening a window is not permission to place the draft in a new browsing context.

`window.open` stays outside Slice 1. A future proposal must separately name other window methods. Do not treat the location units as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M731-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `window.open`.
- Add an inert fixture that calls `window.open` and does not assign `location.href`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other window methods unless those names are added, and do not cover indirect paths.

M731-01 does not authorize checker or test edits, window opening, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `window.open` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no window.open-specific direct guard. Other window methods were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, open, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M731-01 remains owner-gated.

**Unit 731 result:** a distinct `window.open` boundary is documented. Do not implement M731-01 without owner approval.
