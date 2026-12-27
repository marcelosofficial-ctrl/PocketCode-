# Unit 821 — performance.getEntries boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `performance.getEntries`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize performance.getEntries access.

`performance.getEntries` returns a list of performance entries. It is distinct from U820 `document.anchors` and U808 `performance.now`. The preview does not call performance.getEntries.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`performance.getEntries` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getEntries` pattern.
2. The test module has no performance.getEntries fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `getEntries` use.
4. `SECURITY.md` does not define a performance.getEntries policy.

**VERIFIED:** no `performance.getEntries` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `performance.getEntries` call is not covered by U808 or by existing bans. No claim covers `performance.mark` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `performance.getEntries`. Script can obtain performance entries, which can contribute to timing or resource observations. This preview does not call performance.getEntries. Calling performance.getEntries is not permission to measure performance or adapt behavior.

`performance.getEntries` stays outside Slice 1. A future proposal must separately name `performance.mark`. Do not treat U808 or ordinary performance access as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M821-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getEntries`.
- Add an inert fixture that calls `performance.getEntries` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `now` or `mark` unless those names are added, and do not cover indirect paths.

M821-01 does not authorize checker or test edits, performance.getEntries access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getEntries` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no performance.getEntries-specific direct guard. `performance.mark` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, performance.getEntries, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M821-01 remains owner-gated.

**Unit 821 result:** a distinct `performance.getEntries` boundary is documented. Do not implement M821-01 without owner approval.
