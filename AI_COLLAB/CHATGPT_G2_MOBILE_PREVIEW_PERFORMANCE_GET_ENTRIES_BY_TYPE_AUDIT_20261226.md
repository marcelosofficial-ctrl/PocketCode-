# Unit 828 — performance.getEntriesByType boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `performance.getEntriesByType`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize performance.getEntriesByType access.

`performance.getEntriesByType` returns performance entries filtered by type. It is distinct from U821 `performance.getEntries`. The preview does not call performance.getEntriesByType.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`performance.getEntriesByType` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getEntriesByType` pattern.
2. The test module has no performance.getEntriesByType fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `getEntriesByType` use.
4. `SECURITY.md` does not define a performance.getEntriesByType policy.

**VERIFIED:** no `performance.getEntriesByType` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `performance.getEntriesByType` call is not covered by U821 or by existing bans. No claim covers `performance.getEntriesByName` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `performance.getEntriesByType`. Script can obtain type-filtered performance entries, which can contribute to timing or resource observations. This preview does not call performance.getEntriesByType. Calling performance.getEntriesByType is not permission to measure performance or adapt behavior.

`performance.getEntriesByType` stays outside Slice 1. A future proposal must separately name `performance.getEntriesByName`. Do not treat U821 or ordinary performance access as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M828-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getEntriesByType`.
- Add an inert fixture that calls `performance.getEntriesByType` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `getEntries` or `getEntriesByName` unless those names are added, and do not cover indirect paths.

M828-01 does not authorize checker or test edits, performance.getEntriesByType access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getEntriesByType` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no performance.getEntriesByType-specific direct guard. `performance.getEntriesByName` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, performance.getEntriesByType, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M828-01 remains owner-gated.

**Unit 828 result:** a distinct `performance.getEntriesByType` boundary is documented. Do not implement M828-01 without owner approval.
