# Unit 891 — document.createRange boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.createRange`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize document.createRange access.

`document.createRange` creates a Range object. It is distinct from U886 `Range`. The preview does not access document.createRange.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.createRange` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `createRange` pattern.
2. The test module has no document.createRange fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `createRange` use.
4. `SECURITY.md` does not define a document.createRange policy.

**VERIFIED:** no `document.createRange` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.createRange` access is not covered by U886 or by existing bans. No claim covers other range properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.createRange`. Script can create ranges. This preview does not access document.createRange. Accessing document.createRange is not permission to select or modify content.

`document.createRange` stays outside Slice 1. A future proposal must separately name related range properties. Do not treat Range constructor access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M891-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `createRange`.
- Add an inert fixture that calls `document.createRange` and does not use the result for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other range APIs or related properties unless those names are added, and do not cover indirect paths.

M891-01 does not authorize checker or test edits, document.createRange access, range creation, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `createRange` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no document.createRange-specific direct guard. Related range properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, document.createRange, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M891-01 remains owner-gated.

**Unit 891 result:** a distinct `document.createRange` boundary is documented. Do not implement M891-01 without owner approval.
