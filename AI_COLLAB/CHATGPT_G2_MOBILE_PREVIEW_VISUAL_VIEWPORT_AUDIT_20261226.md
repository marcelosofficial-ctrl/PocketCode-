# Unit 792 — visualViewport boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `window.visualViewport`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize visualViewport access.

`window.visualViewport` returns the VisualViewport object for the visual viewport. It is distinct from U791 `window.screenTop`. The preview does not read the visual viewport.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.visualViewport` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `visualViewport` pattern.
2. The test module has no visualViewport fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `visualViewport` use.
4. `SECURITY.md` does not define a visualViewport policy.

**VERIFIED:** no `window.visualViewport` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.visualViewport` read is not covered by existing bans. No claim covers related viewport properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.visualViewport`. Script can read visual viewport metrics, which can contribute to layout adaptation or fingerprinting. This preview does not read the visual viewport. Reading the visual viewport is not permission to adapt layout or to observe viewport changes.

`window.visualViewport` stays outside Slice 1. A future proposal must separately name related properties. Do not treat ordinary window access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M792-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `visualViewport`.
- Add an inert fixture that reads `window.visualViewport` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other viewport APIs unless those names are added, and do not cover indirect paths.

M792-01 does not authorize checker or test edits, visualViewport access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `visualViewport` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no visualViewport-specific direct guard. Related viewport properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, visualViewport, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M792-01 remains owner-gated.

**Unit 792 result:** a distinct `visualViewport` boundary is documented. Do not implement M792-01 without owner approval.
