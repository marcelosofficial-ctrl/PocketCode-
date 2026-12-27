# Unit 837 — navigator.storage boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.storage`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize navigator.storage access.

`navigator.storage` provides the StorageManager interface. It is distinct from U755 storage manager and U836 `performance.navigation`. The preview does not access navigator.storage.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.storage` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `storage` pattern for the navigator property.
2. The test module has no navigator.storage fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `storage` use.
4. `SECURITY.md` does not define a navigator.storage policy.

**VERIFIED:** no `navigator.storage` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.storage` access is not covered by U755 or by existing bans. No claim covers other storage-related properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.storage`. Script can access the StorageManager, which can contribute to storage observations. This preview does not access navigator.storage. Accessing navigator.storage is not permission to query or manage storage.

`navigator.storage` stays outside Slice 1. A future proposal must separately name related storage properties. Do not treat U755 or ordinary navigator access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M837-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `storage`.
- Add an inert fixture that reads `navigator.storage` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover the storage manager unit unless that name is added, and do not cover indirect paths.

M837-01 does not authorize checker or test edits, navigator.storage access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `storage` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no navigator.storage-specific direct guard. Related storage properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, navigator.storage, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M837-01 remains owner-gated.

**Unit 837 result:** a distinct `navigator.storage` boundary is documented. Do not implement M837-01 without owner approval.
