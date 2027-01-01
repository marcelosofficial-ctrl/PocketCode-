# Unit 1029 — navigator.managed boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use managed configuration. `navigator.managed` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize managed-config access.

`navigator.managed.getManagedConfiguration` lets script read enterprise-managed settings. That can obtain external configuration after static checks have passed. It is distinct from ordinary localStorage.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `navigator.managed` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `managed` pattern. The checker bans certain storage APIs. Those checks read the file text. They do not watch managed-config reads made later.
2. The test module has no managed fixture. Not a test run.
3. The preview script does not access `navigator.managed`.
4. `SECURITY.md` does not define a managed-config policy.

**VERIFIED:** no `navigator.managed` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.managed.getManagedConfiguration()` call in inline script is not covered by a managed-config prohibition. The existing storage bans can still fail if those names appear. No claim covers ordinary localStorage.

## Boundary and threat considerations

The relevant surface is `navigator.managed.getManagedConfiguration()`. A script can obtain settings pushed by an administrator. The preview's safety argument depends on no external configuration beyond the current page.

Managed configuration stays outside Slice 1. A future proposal must separately name which managed settings may be read and how the no-external-config boundary remains in force. Do not treat localStorage as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1029-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `navigator.managed`.
- Add an inert fixture that checks for `navigator.managed` without calling getManagedConfiguration.
- Keep a positive control that the existing storage bans remain in force.
- State that lexical checks do not cover ordinary localStorage.

M1029-01 does not authorize checker or test edits, managed config, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.managed` absence.
- **INFERRED:** no managed-config-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, managed, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1029-01 remains owner-gated.

**Unit 1029 result:** a distinct `navigator.managed` boundary is documented. Do not implement M1029-01 without owner approval.
