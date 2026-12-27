# Unit 872 — window.top boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `window.top`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize window.top access.

`window.top` returns a reference to the top-level window. It is distinct from U866 `window.parent` and U865 `window.opener`. The preview does not access window.top.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.top` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `top` pattern for the window property.
2. The test module has no window.top fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `top` use.
4. `SECURITY.md` does not define a window.top policy.

**VERIFIED:** no `window.top` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.top` access is not covered by other window units or by existing bans. No claim covers other window properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.top`. Script can access the top-level window. This preview does not access window.top. Accessing window.top is not permission to communicate or navigate via top.

`window.top` stays outside Slice 1. A future proposal must separately name related window properties. Do not treat parent or opener access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M872-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `top`.
- Add an inert fixture that reads `window.top` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other window properties unless those names are added, and do not cover indirect paths.

M872-01 does not authorize checker or test edits, window.top access, cross-window communication, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `top` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no window.top-specific direct guard. Related window properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, window.top, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M872-01 remains owner-gated.

**Unit 872 result:** a distinct `window.top` boundary is documented. Do not implement M872-01 without owner approval.
