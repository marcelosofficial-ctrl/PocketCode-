# Unit 653 — performance.clearResourceTimings boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `performance.clearResourceTimings`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize clearing resource timings.

`performance.clearResourceTimings()` empties the buffer of resource timing entries. U630 covered `clearMarks`. U634 covered `clearMeasures`. This method erases fetch timings. The preview does not clear them.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`clearResourceTimings` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `clearResourceTimings` pattern.
2. The test module has no clearResourceTimings fixture. Not a test run.
3. The preview does not call `performance.clearResourceTimings`.
4. `SECURITY.md` does not define a resource-timing-clear policy.

**VERIFIED:** no `clearResourceTimings` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `performance.clearResourceTimings()` call is not covered by U630 or U634. No claim covers `getEntriesByType` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `clearResourceTimings`. Script can erase the list of resources the page loaded, including URLs and durations. This preview does not record or erase resource timings. Clearing them is not permission to hide what was fetched.

`performance.clearResourceTimings` stays outside Slice 1. A future proposal must separately name `getEntriesByType`. Do not treat U634 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M653-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `clearResourceTimings`.
- Add an inert fixture that calls `performance.clearResourceTimings` and does not call `clearMarks` or `clearMeasures`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `getEntriesByType` unless that name is added, and do not cover indirect paths.

M653-01 does not authorize checker or test edits, timing erasure, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `clearResourceTimings` absence.
- **INFERRED:** no clearResourceTimings-specific direct guard. `getEntriesByType` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, timing, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M653-01 remains owner-gated.

**Unit 653 result:** a distinct `performance.clearResourceTimings` boundary is documented. Do not implement M653-01 without owner approval.
