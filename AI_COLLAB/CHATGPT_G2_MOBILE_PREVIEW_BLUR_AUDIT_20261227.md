# Unit 880 — blur boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `blur`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize blur access.

`blur` removes focus from an element. It is distinct from U879 `focus`. The preview does not access blur.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`blur` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `blur` pattern.
2. The test module has no blur fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `blur` use.
4. `SECURITY.md` does not define a blur policy.

**VERIFIED:** no `blur` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `blur` access is not covered by U879 or by existing bans. No claim covers other focus properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `blur`. Script can remove focus from elements. This preview does not access blur. Accessing blur is not permission to manage focus or input.

`blur` stays outside Slice 1. A future proposal must separately name related focus properties. Do not treat focus access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M880-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `blur`.
- Add an inert fixture that calls `blur` and does not use the result for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other focus APIs or related properties unless those names are added, and do not cover indirect paths.

M880-01 does not authorize checker or test edits, blur access, focus management, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `blur` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no blur-specific direct guard. Related focus properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, blur, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M880-01 remains owner-gated.

**Unit 880 result:** a distinct `blur` boundary is documented. Do not implement M880-01 without owner approval.
