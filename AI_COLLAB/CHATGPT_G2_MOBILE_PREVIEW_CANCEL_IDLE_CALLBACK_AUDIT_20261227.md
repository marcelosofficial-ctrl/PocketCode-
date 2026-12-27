# Unit 843 — cancelIdleCallback boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `cancelIdleCallback`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize cancelIdleCallback access.

`cancelIdleCallback` cancels a previously scheduled idle callback. It is distinct from U841 `requestIdleCallback`. The preview does not access cancelIdleCallback.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`cancelIdleCallback` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `cancelIdleCallback` pattern.
2. The test module has no cancelIdleCallback fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `cancelIdleCallback` use.
4. `SECURITY.md` does not define a cancelIdleCallback policy.

**VERIFIED:** no `cancelIdleCallback` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `cancelIdleCallback` access is not covered by U841 or by existing bans. No claim covers other scheduling properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `cancelIdleCallback`. Script can cancel scheduled idle work. This preview does not access cancelIdleCallback. Accessing cancelIdleCallback is not permission to schedule or cancel background work.

`cancelIdleCallback` stays outside Slice 1. A future proposal must separately name related scheduling properties. Do not treat U841 or ordinary timeout access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M843-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `cancelIdleCallback`.
- Add an inert fixture that calls `cancelIdleCallback` and does not use the result for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `requestIdleCallback` or related properties unless those names are added, and do not cover indirect paths.

M843-01 does not authorize checker or test edits, cancelIdleCallback access, scheduling, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `cancelIdleCallback` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no cancelIdleCallback-specific direct guard. Related scheduling properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, cancelIdleCallback, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M843-01 remains owner-gated.

**Unit 843 result:** a distinct `cancelIdleCallback` boundary is documented. Do not implement M843-01 without owner approval.
