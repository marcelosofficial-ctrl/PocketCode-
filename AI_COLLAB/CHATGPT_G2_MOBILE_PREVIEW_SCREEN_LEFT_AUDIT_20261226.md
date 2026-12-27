# Unit 790 — screenLeft boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `window.screenLeft`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize screenLeft access.

`window.screenLeft` returns the horizontal distance of the window from the screen left edge (alias of screenX in some browsers). It is distinct from U786 `window.screenX`. The preview does not read the screen position.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.screenLeft` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `screenLeft` pattern.
2. The test module has no screenLeft fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `screenLeft` use.
4. `SECURITY.md` does not define a screenLeft policy.

**VERIFIED:** no `window.screenLeft` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.screenLeft` read is not covered by U786 or by existing bans. No claim covers `screenTop` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.screenLeft`. Script can read the window's horizontal screen position, which can contribute to fingerprinting. This preview does not read the screen position. Reading the screen position is not permission to adapt behavior or to fingerprint the window placement.

`window.screenLeft` stays outside Slice 1. A future proposal must separately name `screenTop`. Do not treat U786 or ordinary window access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M790-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `screenLeft`.
- Add an inert fixture that reads `window.screenLeft` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `screenX` or `screenTop` unless those names are added, and do not cover indirect paths.

M790-01 does not authorize checker or test edits, screenLeft access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `screenLeft` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no screenLeft-specific direct guard. `screenTop` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, screenLeft, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M790-01 remains owner-gated.

**Unit 790 result:** a distinct `screenLeft` boundary is documented. Do not implement M790-01 without owner approval.
