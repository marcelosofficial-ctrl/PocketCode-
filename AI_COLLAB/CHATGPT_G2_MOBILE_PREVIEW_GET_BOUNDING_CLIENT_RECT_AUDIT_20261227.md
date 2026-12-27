# Unit 861 — getBoundingClientRect boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `getBoundingClientRect`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize getBoundingClientRect access.

`getBoundingClientRect` returns the bounding rectangle of an element. It is distinct from other layout APIs. The preview does not access getBoundingClientRect.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`getBoundingClientRect` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getBoundingClientRect` pattern.
2. The test module has no getBoundingClientRect fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `getBoundingClientRect` use.
4. `SECURITY.md` does not define a getBoundingClientRect policy.

**VERIFIED:** no `getBoundingClientRect` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `getBoundingClientRect` access is not covered by existing bans. No claim covers other layout properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `getBoundingClientRect`. Script can measure element bounds. This preview does not access getBoundingClientRect. Accessing getBoundingClientRect is not permission to measure layout or position.

`getBoundingClientRect` stays outside Slice 1. A future proposal must separately name related layout properties. Do not treat other measurement access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M861-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getBoundingClientRect`.
- Add an inert fixture that calls `getBoundingClientRect` and does not use the result for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other layout APIs or related properties unless those names are added, and do not cover indirect paths.

M861-01 does not authorize checker or test edits, getBoundingClientRect access, measurement, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getBoundingClientRect` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no getBoundingClientRect-specific direct guard. Related layout properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, getBoundingClientRect, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M861-01 remains owner-gated.

**Unit 861 result:** a distinct `getBoundingClientRect` boundary is documented. Do not implement M861-01 without owner approval.
