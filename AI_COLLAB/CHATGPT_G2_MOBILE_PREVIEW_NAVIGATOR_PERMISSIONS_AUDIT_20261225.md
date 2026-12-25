# Unit 319 — navigator.permissions boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `cf4de77bfce3415f052ae4ed24df018766ef2f77`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Permissions API. `navigator.permissions` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize permission queries.

`navigator.permissions.query` lets script check the status of various permissions. That can reveal user choices after static checks have passed. It is distinct from ordinary capability detection and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `navigator.permissions` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `permissions` or `query` pattern for this API. The checker bans certain APIs. Those checks read the file text. They do not watch permission queries made later.
2. The test module has no permissions fixture. Not a test run.
3. The preview script does not access `navigator.permissions`.
4. `SECURITY.md` does not define a permissions-query policy.

**VERIFIED:** no `navigator.permissions` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.permissions.query(...)` call in inline script is not covered by a permissions-query prohibition. Existing bans can still fail if those names appear in the source text. No claim covers other permission paths.

## Boundary and threat considerations

The relevant surface is `navigator.permissions.query` and `PermissionStatus`. A script can observe permission states. The preview's safety argument depends on no unexpected capability probing beyond the current page session.

Permissions API stays outside Slice 1. A future proposal must separately name which permissions may be queried and how the no-telemetry boundary remains in force. Do not treat feature detection as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M319-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `permissions.query` or `PermissionStatus`.
- Add an inert fixture that checks for `navigator.permissions` without querying.
- Keep a positive control that the existing capability checks remain allowed.
- State that lexical checks do not cover other permission APIs or indirect paths.

M319-01 does not authorize checker or test edits, permission queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.permissions` absence.
- **INFERRED:** no permissions-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, permissions, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M319-01 remains owner-gated.

**Unit 319 result:** a distinct `navigator.permissions` boundary is documented. Do not implement M319-01 without owner approval.
