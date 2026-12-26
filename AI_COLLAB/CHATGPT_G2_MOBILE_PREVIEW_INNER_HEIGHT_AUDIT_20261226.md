# Unit 768 — innerHeight boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `window.innerHeight`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize inner-height access.

`window.innerHeight` returns the interior height of the window in pixels. It is distinct from U766 `screen.height` and from U767 `window.innerWidth`. The preview does not read the inner height.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.innerHeight` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `innerHeight` pattern.
2. The test module has no innerHeight fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `innerHeight` use.
4. `SECURITY.md` does not define an innerHeight policy.

**VERIFIED:** no `innerHeight` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.innerHeight` read is not covered by U766 or U767 or by existing bans. No claim covers other viewport properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.innerHeight`. Script can read the interior height of the window, which can contribute to fingerprinting. This preview does not read the inner height. Reading the inner height is not permission to adapt layout or to fingerprint the viewport.

`window.innerHeight` stays outside Slice 1. A future proposal must keep it separate from `screen.height` and `window.innerWidth`. Do not treat U766 or U767 as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M768-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `innerHeight`.
- Add an inert fixture that reads `window.innerHeight` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `screen.height` or `window.innerWidth` unless those names are added, and do not cover indirect paths.

M768-01 does not authorize checker or test edits, inner-height access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `innerHeight` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no innerHeight-specific direct guard. Other viewport properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, viewport, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M768-01 remains owner-gated.

**Unit 768 result:** a distinct `innerHeight` boundary is documented. Do not implement M768-01 without owner approval.
