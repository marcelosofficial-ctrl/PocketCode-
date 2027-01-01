# Unit 1035 — permissions.query boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not query permissions. `permissions.query` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize permission queries.

`navigator.permissions.query` lets script check the status of various permissions. That can probe device capabilities after static checks have passed. It is distinct from the actual permission prompts.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `permissions.query` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `permissions` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch permission queries made later.
2. The test module has no permissions.query fixture. Not a test run.
3. The preview script does not call `navigator.permissions.query`.
4. `SECURITY.md` does not define a permissions-query policy.

**VERIFIED:** no `permissions.query` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.permissions.query(...)` call in inline script is not covered by a permissions-query prohibition. The existing bans can still fail if those names appear. No claim covers the actual permission prompts.

## Boundary and threat considerations

The relevant surface is `navigator.permissions.query({name})`. A script can learn whether geolocation, notifications, or other features are allowed. The preview's safety argument depends on no capability probing beyond the current page.

Permission queries stay outside Slice 1. A future proposal must separately name which permissions may be queried and how the no-probe boundary remains in force. Do not treat the actual permission prompts as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1035-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `permissions.query`.
- Add an inert fixture that calls `permissions.query` without acting on the result.
- Keep a positive control that the existing dynamic-code bans remain in force.
- State that lexical checks do not cover the actual prompts.

M1035-01 does not authorize checker or test edits, permission queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `permissions.query` absence.
- **INFERRED:** no permissions-query-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, permissions, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1035-01 remains owner-gated.

**Unit 1035 result:** a distinct `permissions.query` boundary is documented. Do not implement M1035-01 without owner approval.
