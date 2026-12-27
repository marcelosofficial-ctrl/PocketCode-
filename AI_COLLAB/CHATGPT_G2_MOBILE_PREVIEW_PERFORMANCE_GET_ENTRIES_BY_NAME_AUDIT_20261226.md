# Unit 829 — performance.getEntriesByName boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `performance.getEntriesByName`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize performance.getEntriesByName access.

`performance.getEntriesByName` returns performance entries filtered by name. It is distinct from U828 `performance.getEntriesByType` and U821 `performance.getEntries`. The preview does not call performance.getEntriesByName.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`performance.getEntriesByName` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getEntriesByName` pattern.
2. The test module has no performance.getEntriesByName fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `getEntriesByName` use.
4. `SECURITY.md` does not define a performance.getEntriesByName policy.

**VERIFIED:** no `performance.getEntriesByName` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `performance.getEntriesByName` call is not covered by U821, U828, or by existing bans. No claim covers `navigator.permissions` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `performance.getEntriesByName`. Script can obtain name-filtered performance entries, which can contribute to timing observations. This preview does not call performance.getEntriesByName. Calling performance.getEntriesByName is not permission to measure performance or adapt behavior.

`performance.getEntriesByName` stays outside Slice 1. A future proposal must separately name `navigator.permissions`. Do not treat U821, U828, or ordinary performance access as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M829-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getEntriesByName`.
- Add an inert fixture that calls `performance.getEntriesByName` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `getEntries` or `getEntriesByType` unless those names are added, and do not cover indirect paths.

M829-01 does not authorize checker or test edits, performance.getEntriesByName access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getEntriesByName` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no performance.getEntriesByName-specific direct guard. `navigator.permissions` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, performance.getEntriesByName, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M829-01 remains owner-gated.

**Unit 829 result:** a distinct `performance.getEntriesByName` boundary is documented. Do not implement M829-01 without owner approval.
