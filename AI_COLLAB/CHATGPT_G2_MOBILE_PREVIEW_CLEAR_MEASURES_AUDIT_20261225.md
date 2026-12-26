# Unit 634 — performance.clearMeasures boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `performance.clearMeasures`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize clearing performance measures.

`performance.clearMeasures(name)` deletes named measures. U630 covered `performance.clearMarks`. U532 covered `performance.measure`. This method erases measures. The preview does not clear them.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`performance.clearMeasures` was re-scanned across those bytes on 2026-12-26. Live HEAD before this batch was `f120fc376533b7043cd84a8afb0519be5be15734`. U633 was not issued.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `clearMeasures` pattern.
2. The test module has no clearMeasures fixture. Not a test run.
3. The preview does not call `performance.clearMeasures`.
4. `SECURITY.md` does not define a clear-measures policy.

**VERIFIED:** no `clearMeasures` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `performance.clearMeasures()` call is not covered by U630 or U532. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `clearMeasures`. Script can erase a duration another part of the page recorded. This preview does not record or erase measures. Clearing measures is not permission to hide timing.

`performance.clearMeasures` stays outside Slice 1. A future proposal must keep it separate from `clearMarks`. Do not treat U630 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M634-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `clearMeasures`.
- Add an inert fixture that calls `performance.clearMeasures` and does not call `performance.clearMarks`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M634-01 does not authorize checker or test edits, timing erasure, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `clearMeasures` absence.
- **INFERRED:** no clearMeasures-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, timing, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M634-01 remains owner-gated.

**Unit 634 result:** a distinct `performance.clearMeasures` boundary is documented. Do not implement M634-01 without owner approval.
