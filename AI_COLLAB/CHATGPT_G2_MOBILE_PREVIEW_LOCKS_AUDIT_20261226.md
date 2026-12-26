# Unit 756 — locks boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.locks`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize lock-manager access.

`navigator.locks.request(name, callback)` acquires an exclusive or shared lock. The preview does not acquire locks.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.locks` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `locks` pattern for the navigator property.
2. The test module has no locks fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `locks` use.
4. `SECURITY.md` does not define a locks policy.

**VERIFIED:** no `navigator.locks` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.locks.request(...)` call is not covered by existing bans. No claim covers other coordination APIs as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.locks`. Script can acquire named locks that coordinate across browsing contexts. This preview does not acquire locks. Acquiring a lock is not permission to coordinate with other contexts or to hold resources.

`navigator.locks` stays outside Slice 1. A future proposal must separately name other coordination APIs. Do not treat ordinary navigator access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M756-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `locks`.
- Add an inert fixture that references `navigator.locks` and does not call `request`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other coordination APIs unless those names are added, and do not cover indirect paths.

M756-01 does not authorize checker or test edits, lock-manager access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `locks` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no locks-specific direct guard. Other coordination APIs were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, locks, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M756-01 remains owner-gated.

**Unit 756 result:** a distinct `locks` boundary is documented. Do not implement M756-01 without owner approval.
