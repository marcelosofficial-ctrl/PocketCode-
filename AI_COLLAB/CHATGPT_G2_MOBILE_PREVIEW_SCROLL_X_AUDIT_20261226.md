# Unit 784 — scrollX boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `window.scrollX`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize scrollX access.

`window.scrollX` returns the horizontal scroll offset. It is distinct from U783 `screen.pixelDepth`. The preview does not read the scroll offset.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.scrollX` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `scrollX` pattern.
2. The test module has no scrollX fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `scrollX` use.
4. `SECURITY.md` does not define a scrollX policy.

**VERIFIED:** no `window.scrollX` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.scrollX` read is not covered by existing bans. No claim covers `scrollY` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.scrollX`. Script can read the horizontal scroll position, which can contribute to layout or fingerprinting observations. This preview does not read the scroll offset. Reading the scroll offset is not permission to adapt layout or to observe user scrolling.

`window.scrollX` stays outside Slice 1. A future proposal must separately name `scrollY`. Do not treat ordinary window access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M784-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `scrollX`.
- Add an inert fixture that reads `window.scrollX` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `scrollY` unless that name is added, and do not cover indirect paths.

M784-01 does not authorize checker or test edits, scrollX access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `scrollX` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no scrollX-specific direct guard. `scrollY` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, scrollX, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M784-01 remains owner-gated.

**Unit 784 result:** a distinct `scrollX` boundary is documented. Do not implement M784-01 without owner approval.
