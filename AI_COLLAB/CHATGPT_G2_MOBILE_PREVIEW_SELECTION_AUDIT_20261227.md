# Unit 895 — Selection boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `Selection`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize Selection access.

`Selection` represents the current selection. It is distinct from U857 `getSelection` and U886 `Range`. The preview does not access Selection.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`Selection` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `Selection` pattern.
2. The test module has no Selection fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `Selection` use.
4. `SECURITY.md` does not define a Selection policy.

**VERIFIED:** no `Selection` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `Selection` access is not covered by other selection units or by existing bans. No claim covers other selection properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `Selection`. Script can access selection objects. This preview does not access Selection. Accessing Selection is not permission to read or modify selection.

`Selection` stays outside Slice 1. A future proposal must separately name related selection properties. Do not treat getSelection or Range access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M895-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `Selection`.
- Add an inert fixture that constructs or accesses `Selection` and does not use the result for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other selection APIs or related properties unless those names are added, and do not cover indirect paths.

M895-01 does not authorize checker or test edits, Selection access, selection manipulation, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `Selection` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no Selection-specific direct guard. Related selection properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, Selection, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M895-01 remains owner-gated.

**Unit 895 result:** a distinct `Selection` boundary is documented. Do not implement M895-01 without owner approval.
