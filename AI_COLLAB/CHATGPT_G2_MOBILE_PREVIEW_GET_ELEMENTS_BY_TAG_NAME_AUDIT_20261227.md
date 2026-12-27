# Unit 881 — getElementsByTagName boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `getElementsByTagName`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize getElementsByTagName access.

`getElementsByTagName` selects elements by tag name. It is distinct from U874 `getElementById` and U873 `querySelectorAll`. The preview does not access getElementsByTagName.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`getElementsByTagName` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getElementsByTagName` pattern.
2. The test module has no getElementsByTagName fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `getElementsByTagName` use.
4. `SECURITY.md` does not define a getElementsByTagName policy.

**VERIFIED:** no `getElementsByTagName` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `getElementsByTagName` access is not covered by other query units or by existing bans. No claim covers other query properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `getElementsByTagName`. Script can select elements by tag. This preview does not access getElementsByTagName. Accessing getElementsByTagName is not permission to query or traverse the DOM.

`getElementsByTagName` stays outside Slice 1. A future proposal must separately name related query properties. Do not treat getElementById or querySelectorAll access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M881-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getElementsByTagName`.
- Add an inert fixture that calls `getElementsByTagName` and does not use the result for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other query APIs or related properties unless those names are added, and do not cover indirect paths.

M881-01 does not authorize checker or test edits, getElementsByTagName access, DOM querying, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getElementsByTagName` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no getElementsByTagName-specific direct guard. Related query properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, getElementsByTagName, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M881-01 remains owner-gated.

**Unit 881 result:** a distinct `getElementsByTagName` boundary is documented. Do not implement M881-01 without owner approval.
