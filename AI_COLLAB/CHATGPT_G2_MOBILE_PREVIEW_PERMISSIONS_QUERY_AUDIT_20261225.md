# Unit 649 — navigator.permissions.query boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `permissions.query`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a permission query.

`navigator.permissions.query({name})` asks whether a permission is granted, denied, or prompt. It does not itself grant the permission. The preview does not query permissions.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`permissions.query` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `permissions.query` pattern.
2. The test module has no permissions.query fixture. Not a test run.
3. The preview does not call `navigator.permissions.query`.
4. `SECURITY.md` does not define a permissions-query policy.

**VERIFIED:** no `permissions.query` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `navigator.permissions.query` call is not covered by a permission prompt that does not exist in these bytes. No claim covers `Notification.permission` as this method, or indirect paths.

## Boundary and threat considerations

The relevant surface is `permissions.query`. The result can say the camera, the microphone, or notifications are already allowed, without showing a new prompt. Script can then take a different path. This preview does not ask. A permission query is not permission to inspect those states.

`navigator.permissions.query` stays outside Slice 1. A future proposal must name which permission names are in scope. Do not treat a Notification audit as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M649-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `permissions.query`.
- Add an inert fixture that calls `navigator.permissions.query` and does not read `Notification.permission`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M649-01 does not authorize checker or test edits, permission queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `permissions.query` absence.
- **INFERRED:** no permissions.query-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, permissions, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M649-01 remains owner-gated.

**Unit 649 result:** a distinct `navigator.permissions.query` boundary is documented. Do not implement M649-01 without owner approval.
