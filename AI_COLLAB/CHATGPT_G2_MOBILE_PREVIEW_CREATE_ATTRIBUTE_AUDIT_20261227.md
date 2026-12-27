# Unit 863 — document.createAttribute boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.createAttribute`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize document.createAttribute access.

`document.createAttribute` creates an attribute node. It is distinct from U838 `document.createElementNS` and other create methods. The preview does not access document.createAttribute.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.createAttribute` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `createAttribute` pattern.
2. The test module has no document.createAttribute fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `createAttribute` use.
4. `SECURITY.md` does not define a document.createAttribute policy.

**VERIFIED:** no `document.createAttribute` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.createAttribute` access is not covered by other create units or by existing bans. No claim covers other attribute properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.createAttribute`. Script can create attribute nodes. This preview does not access document.createAttribute. Accessing document.createAttribute is not permission to create or set attributes.

`document.createAttribute` stays outside Slice 1. A future proposal must separately name related attribute properties. Do not treat createElementNS or other create access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M863-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `createAttribute`.
- Add an inert fixture that calls `document.createAttribute` and does not use the result for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other create APIs or related properties unless those names are added, and do not cover indirect paths.

M863-01 does not authorize checker or test edits, document.createAttribute access, attribute creation, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `createAttribute` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no document.createAttribute-specific direct guard. Related attribute properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, document.createAttribute, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M863-01 remains owner-gated.

**Unit 863 result:** a distinct `document.createAttribute` boundary is documented. Do not implement M863-01 without owner approval.
