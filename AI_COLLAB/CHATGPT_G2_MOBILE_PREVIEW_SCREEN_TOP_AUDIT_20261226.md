# Unit 791 — screenTop boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `window.screenTop`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize screenTop access.

`window.screenTop` returns the vertical distance of the window from the screen top edge (alias of screenY in some browsers). It is distinct from U790 `window.screenLeft` and U787 `window.screenY`. The preview does not read the screen position.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.screenTop` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `screenTop` pattern.
2. The test module has no screenTop fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `screenTop` use.
4. `SECURITY.md` does not define a screenTop policy.

**VERIFIED:** no `window.screenTop` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.screenTop` read is not covered by U790 or by existing bans. No claim covers `visualViewport` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.screenTop`. Script can read the window's vertical screen position, which can contribute to fingerprinting. This preview does not read the screen position. Reading the screen position is not permission to adapt behavior or to fingerprint the window placement.

`window.screenTop` stays outside Slice 1. A future proposal must separately name `visualViewport`. Do not treat U790 or ordinary window access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M791-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `screenTop`.
- Add an inert fixture that reads `window.screenTop` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `screenLeft` or `screenY` unless those names are added, and do not cover indirect paths.

M791-01 does not authorize checker or test edits, screenTop access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `screenTop` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no screenTop-specific direct guard. `visualViewport` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, screenTop, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M791-01 remains owner-gated.

**Unit 791 result:** a distinct `screenTop` boundary is documented. Do not implement M791-01 without owner approval.
