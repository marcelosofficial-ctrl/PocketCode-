# Unit 767 — innerWidth boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `window.innerWidth`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize inner-width access.

`window.innerWidth` returns the interior width of the window in pixels. It is distinct from U765 `screen.width`. The preview does not read the inner width.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.innerWidth` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `innerWidth` pattern.
2. The test module has no innerWidth fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `innerWidth` use.
4. `SECURITY.md` does not define an innerWidth policy.

**VERIFIED:** no `innerWidth` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.innerWidth` read is not covered by U765 or by existing bans. No claim covers `window.innerHeight` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.innerWidth`. Script can read the interior width of the window, which can contribute to fingerprinting. This preview does not read the inner width. Reading the inner width is not permission to adapt layout or to fingerprint the viewport.

`window.innerWidth` stays outside Slice 1. A future proposal must keep it separate from `screen.width` and separately name `window.innerHeight`. Do not treat U765 as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M767-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `innerWidth`.
- Add an inert fixture that reads `window.innerWidth` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `screen.width` or `window.innerHeight` unless those names are added, and do not cover indirect paths.

M767-01 does not authorize checker or test edits, inner-width access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `innerWidth` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no innerWidth-specific direct guard. `window.innerHeight` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, viewport, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M767-01 remains owner-gated.

**Unit 767 result:** a distinct `innerWidth` boundary is documented. Do not implement M767-01 without owner approval.
