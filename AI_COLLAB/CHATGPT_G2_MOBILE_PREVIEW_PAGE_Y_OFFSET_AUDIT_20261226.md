# Unit 789 — pageYOffset boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `window.pageYOffset`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize pageYOffset access.

`window.pageYOffset` is an alias for the vertical scroll offset. It is distinct from U788 `window.pageXOffset` and U785 `window.scrollY`. The preview does not read the page offset.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.pageYOffset` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `pageYOffset` pattern.
2. The test module has no pageYOffset fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `pageYOffset` use.
4. `SECURITY.md` does not define a pageYOffset policy.

**VERIFIED:** no `window.pageYOffset` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.pageYOffset` read is not covered by U788 or by existing bans. No claim covers `screenLeft` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.pageYOffset`. Script can read the vertical page offset, which can contribute to layout observations. This preview does not read the page offset. Reading the page offset is not permission to adapt layout or to observe scrolling.

`window.pageYOffset` stays outside Slice 1. A future proposal must separately name `screenLeft`. Do not treat U788 or ordinary window access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M789-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `pageYOffset`.
- Add an inert fixture that reads `window.pageYOffset` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `pageXOffset` or `scrollY` unless those names are added, and do not cover indirect paths.

M789-01 does not authorize checker or test edits, pageYOffset access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `pageYOffset` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no pageYOffset-specific direct guard. `screenLeft` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, pageYOffset, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M789-01 remains owner-gated.

**Unit 789 result:** a distinct `pageYOffset` boundary is documented. Do not implement M789-01 without owner approval.
