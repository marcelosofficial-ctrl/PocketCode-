# Unit 738 — permissions.query boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.permissions.query`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize permission queries.

`navigator.permissions.query({name})` returns the permission status for a named permission. The preview does not query permissions.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.permissions.query` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `permissions.query` pattern.
2. The test module has no permissions.query fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `permissions.query` use.
4. `SECURITY.md` does not define a permissions.query policy.

**VERIFIED:** no `permissions.query` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.permissions.query(...)` call is not covered by existing bans. No claim covers other permission methods as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.permissions.query`. Script can query the status of permissions such as geolocation or notifications. This preview does not query permissions. Querying permissions is not permission to request them or to collect related data.

`navigator.permissions.query` stays outside Slice 1. A future proposal must separately name other permission methods. Do not treat ordinary navigator access as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M738-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `permissions.query`.
- Add an inert fixture that calls `navigator.permissions.query` and does not request a permission.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other permission methods unless those names are added, and do not cover indirect paths.

M738-01 does not authorize checker or test edits, permission queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `permissions.query` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no permissions.query-specific direct guard. Other permission methods were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, permissions, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M738-01 remains owner-gated.

**Unit 738 result:** a distinct `permissions.query` boundary is documented. Do not implement M738-01 without owner approval.
