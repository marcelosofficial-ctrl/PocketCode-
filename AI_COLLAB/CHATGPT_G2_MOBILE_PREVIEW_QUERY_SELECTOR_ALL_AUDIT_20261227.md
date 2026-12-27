# Unit 873 — querySelectorAll boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `querySelectorAll`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize querySelectorAll access.

`querySelectorAll` selects all elements matching a CSS selector. It is distinct from U868 `querySelector`. The preview does not access querySelectorAll.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`querySelectorAll` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `querySelectorAll` pattern.
2. The test module has no querySelectorAll fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `querySelectorAll` use.
4. `SECURITY.md` does not define a querySelectorAll policy.

**VERIFIED:** no `querySelectorAll` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `querySelectorAll` access is not covered by U868 or by existing bans. No claim covers other query properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `querySelectorAll`. Script can select multiple elements by CSS selector. This preview does not access querySelectorAll. Accessing querySelectorAll is not permission to query or traverse the DOM.

`querySelectorAll` stays outside Slice 1. A future proposal must separately name related query properties. Do not treat querySelector access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M873-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `querySelectorAll`.
- Add an inert fixture that calls `querySelectorAll` and does not use the result for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other query APIs or related properties unless those names are added, and do not cover indirect paths.

M873-01 does not authorize checker or test edits, querySelectorAll access, DOM querying, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `querySelectorAll` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no querySelectorAll-specific direct guard. Related query properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, querySelectorAll, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M873-01 remains owner-gated.

**Unit 873 result:** a distinct `querySelectorAll` boundary is documented. Do not implement M873-01 without owner approval.
