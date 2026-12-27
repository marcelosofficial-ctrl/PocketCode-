# Unit 856 — XMLSerializer boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `XMLSerializer`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize XMLSerializer access.

`XMLSerializer` serializes DOM nodes to strings. It is distinct from U855 `DOMParser`. The preview does not access XMLSerializer.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`XMLSerializer` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `XMLSerializer` pattern.
2. The test module has no XMLSerializer fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `XMLSerializer` use.
4. `SECURITY.md` does not define an XMLSerializer policy.

**VERIFIED:** no `XMLSerializer` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `XMLSerializer` access is not covered by U855 or by existing bans. No claim covers other serialization properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `XMLSerializer`. Script can serialize DOM to markup. This preview does not access XMLSerializer. Accessing XMLSerializer is not permission to serialize or export content.

`XMLSerializer` stays outside Slice 1. A future proposal must separately name related serialization properties. Do not treat DOMParser access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M856-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `XMLSerializer`.
- Add an inert fixture that constructs `new XMLSerializer` and does not use the result for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other serializers or related properties unless those names are added, and do not cover indirect paths.

M856-01 does not authorize checker or test edits, XMLSerializer access, serialization, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `XMLSerializer` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no XMLSerializer-specific direct guard. Related serialization properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, XMLSerializer, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M856-01 remains owner-gated.

**Unit 856 result:** a distinct `XMLSerializer` boundary is documented. Do not implement M856-01 without owner approval.
