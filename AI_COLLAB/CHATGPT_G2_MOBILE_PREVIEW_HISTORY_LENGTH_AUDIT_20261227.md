# Unit 859 — history.length boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `history.length`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize history.length access.

`history.length` returns the number of entries in the session history. It is distinct from U698 `history.back`, U704 `history.forward`, and U705 `history.go`. The preview does not access history.length.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`history.length` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `length` pattern for the history property.
2. The test module has no history.length fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `length` use.
4. `SECURITY.md` does not define a history.length policy.

**VERIFIED:** no `history.length` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `history.length` access is not covered by other history units or by existing bans. No claim covers other history properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `history.length`. Script can read the history length. This preview does not access history.length. Accessing history.length is not permission to inspect or navigate history.

`history.length` stays outside Slice 1. A future proposal must separately name related history properties. Do not treat back/forward/go access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M859-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `length`.
- Add an inert fixture that reads `history.length` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other history properties unless those names are added, and do not cover indirect paths.

M859-01 does not authorize checker or test edits, history.length access, history inspection, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `length` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no history.length-specific direct guard. Related history properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, history.length, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M859-01 remains owner-gated.

**Unit 859 result:** a distinct `history.length` boundary is documented. Do not implement M859-01 without owner approval.
