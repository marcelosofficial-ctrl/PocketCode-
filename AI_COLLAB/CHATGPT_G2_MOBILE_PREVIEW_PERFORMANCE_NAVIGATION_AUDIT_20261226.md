# Unit 836 — performance.navigation boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `performance.navigation`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize performance.navigation access.

`performance.navigation` provides information about the navigation type and redirect count. It is distinct from U835 `queueMicrotask` and U821 `performance.getEntries`. The preview does not access performance.navigation.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`performance.navigation` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `navigation` pattern for the performance property.
2. The test module has no performance.navigation fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `navigation` use.
4. `SECURITY.md` does not define a performance.navigation policy.

**VERIFIED:** no `performance.navigation` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `performance.navigation` access is not covered by U821 or by existing bans. No claim covers `navigator.storage` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `performance.navigation`. Script can access navigation type information, which can contribute to navigation observations. This preview does not access performance.navigation. Accessing performance.navigation is not permission to observe or adapt to navigation type.

`performance.navigation` stays outside Slice 1. A future proposal must separately name `navigator.storage`. Do not treat U821 or ordinary performance access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M836-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `navigation`.
- Add an inert fixture that reads `performance.navigation` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `getEntries` or `storage` unless those names are added, and do not cover indirect paths.

M836-01 does not authorize checker or test edits, performance.navigation access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigation` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no performance.navigation-specific direct guard. `navigator.storage` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, performance.navigation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M836-01 remains owner-gated.

**Unit 836 result:** a distinct `performance.navigation` boundary is documented. Do not implement M836-01 without owner approval.
