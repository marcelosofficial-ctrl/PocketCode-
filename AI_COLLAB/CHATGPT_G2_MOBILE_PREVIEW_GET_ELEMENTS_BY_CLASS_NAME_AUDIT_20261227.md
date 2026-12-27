# Unit 887 — getElementsByClassName boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `getElementsByClassName`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize getElementsByClassName access.

`getElementsByClassName` selects elements by class name. It is distinct from U881 `getElementsByTagName` and U875 `classList`. The preview does not access getElementsByClassName.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`getElementsByClassName` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getElementsByClassName` pattern.
2. The test module has no getElementsByClassName fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `getElementsByClassName` use.
4. `SECURITY.md` does not define a getElementsByClassName policy.

**VERIFIED:** no `getElementsByClassName` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `getElementsByClassName` access is not covered by other query or class units or by existing bans. No claim covers other query properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `getElementsByClassName`. Script can select elements by class. This preview does not access getElementsByClassName. Accessing getElementsByClassName is not permission to query or traverse the DOM.

`getElementsByClassName` stays outside Slice 1. A future proposal must separately name related query properties. Do not treat getElementsByTagName or classList access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M887-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getElementsByClassName`.
- Add an inert fixture that calls `getElementsByClassName` and does not use the result for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other query APIs or related properties unless those names are added, and do not cover indirect paths.

M887-01 does not authorize checker or test edits, getElementsByClassName access, DOM querying, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getElementsByClassName` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no getElementsByClassName-specific direct guard. Related query properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, getElementsByClassName, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M887-01 remains owner-gated.

**Unit 887 result:** a distinct `getElementsByClassName` boundary is documented. Do not implement M887-01 without owner approval.
