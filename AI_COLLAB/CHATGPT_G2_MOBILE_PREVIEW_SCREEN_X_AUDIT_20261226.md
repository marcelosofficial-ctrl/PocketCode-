# Unit 786 — screenX boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `window.screenX`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize screenX access.

`window.screenX` returns the horizontal distance of the window from the screen left edge. It is distinct from U785 `window.scrollY`. The preview does not read the screen position.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.screenX` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `screenX` pattern.
2. The test module has no screenX fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `screenX` use.
4. `SECURITY.md` does not define a screenX policy.

**VERIFIED:** no `window.screenX` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.screenX` read is not covered by existing bans. No claim covers `screenY` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.screenX`. Script can read the window's horizontal screen position, which can contribute to fingerprinting. This preview does not read the screen position. Reading the screen position is not permission to adapt behavior or to fingerprint the window placement.

`window.screenX` stays outside Slice 1. A future proposal must separately name `screenY`. Do not treat ordinary window access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M786-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `screenX`.
- Add an inert fixture that reads `window.screenX` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `screenY` unless that name is added, and do not cover indirect paths.

M786-01 does not authorize checker or test edits, screenX access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `screenX` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no screenX-specific direct guard. `screenY` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, screenX, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M786-01 remains owner-gated.

**Unit 786 result:** a distinct `screenX` boundary is documented. Do not implement M786-01 without owner approval.
