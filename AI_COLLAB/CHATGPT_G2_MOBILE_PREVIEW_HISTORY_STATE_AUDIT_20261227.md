# Unit 864 — history.state boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `history.state`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize history.state access.

`history.state` returns the state object associated with the current history entry. It is distinct from U859 `history.length` and other history methods. The preview does not access history.state.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`history.state` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `state` pattern for the history property.
2. The test module has no history.state fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `state` use.
4. `SECURITY.md` does not define a history.state policy.

**VERIFIED:** no `history.state` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `history.state` access is not covered by other history units or by existing bans. No claim covers other history properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `history.state`. Script can read the history state. This preview does not access history.state. Accessing history.state is not permission to inspect or store history state.

`history.state` stays outside Slice 1. A future proposal must separately name related history properties. Do not treat length or navigation access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M864-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `state`.
- Add an inert fixture that reads `history.state` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other history properties unless those names are added, and do not cover indirect paths.

M864-01 does not authorize checker or test edits, history.state access, state inspection, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `state` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no history.state-specific direct guard. Related history properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, history.state, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M864-01 remains owner-gated.

**Unit 864 result:** a distinct `history.state` boundary is documented. Do not implement M864-01 without owner approval.
