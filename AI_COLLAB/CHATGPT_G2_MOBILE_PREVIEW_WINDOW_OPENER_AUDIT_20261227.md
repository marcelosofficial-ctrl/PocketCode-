# Unit 865 — window.opener boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `window.opener`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize window.opener access.

`window.opener` returns a reference to the window that opened the current window. It is distinct from U731 `window.open`. The preview does not access window.opener.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.opener` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `opener` pattern.
2. The test module has no window.opener fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `opener` use.
4. `SECURITY.md` does not define a window.opener policy.

**VERIFIED:** no `window.opener` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.opener` access is not covered by U731 or by existing bans. No claim covers other window properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.opener`. Script can access the opener window. This preview does not access window.opener. Accessing window.opener is not permission to communicate or navigate via opener.

`window.opener` stays outside Slice 1. A future proposal must separately name related window properties. Do not treat window.open access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M865-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `opener`.
- Add an inert fixture that reads `window.opener` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other window properties unless those names are added, and do not cover indirect paths.

M865-01 does not authorize checker or test edits, window.opener access, cross-window communication, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `opener` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no window.opener-specific direct guard. Related window properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, window.opener, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M865-01 remains owner-gated.

**Unit 865 result:** a distinct `window.opener` boundary is documented. Do not implement M865-01 without owner approval.
