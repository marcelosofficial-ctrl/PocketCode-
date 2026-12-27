# Unit 842 — performance.timing boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `performance.timing`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize performance.timing access.

`performance.timing` provides timing information about the page load. It is distinct from U841 `requestIdleCallback` and U808 `performance.now`. The preview does not access performance.timing.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`performance.timing` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `timing` pattern for the performance property.
2. The test module has no performance.timing fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `timing` use.
4. `SECURITY.md` does not define a performance.timing policy.

**VERIFIED:** no `performance.timing` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `performance.timing` access is not covered by U808 or by existing bans. No claim covers other performance properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `performance.timing`. Script can access page load timing information, which can contribute to timing observations. This preview does not access performance.timing. Accessing performance.timing is not permission to measure performance or adapt behavior.

`performance.timing` stays outside Slice 1. A future proposal must separately name related performance properties. Do not treat U808 or ordinary performance access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M842-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `timing`.
- Add an inert fixture that reads `performance.timing` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `now` or related properties unless those names are added, and do not cover indirect paths.

M842-01 does not authorize checker or test edits, performance.timing access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `timing` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no performance.timing-specific direct guard. Related performance properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, performance.timing, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M842-01 remains owner-gated.

**Unit 842 result:** a distinct `performance.timing` boundary is documented. Do not implement M842-01 without owner approval.
