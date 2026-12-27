# Unit 830 — navigator.permissions boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.permissions`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize navigator.permissions access.

`navigator.permissions` provides the Permissions API interface. It is distinct from U738 `permissions.query` and U829 `performance.getEntriesByName`. The preview does not access navigator.permissions.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.permissions` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `permissions` pattern for the navigator property.
2. The test module has no navigator.permissions fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `permissions` use.
4. `SECURITY.md` does not define a navigator.permissions policy.

**VERIFIED:** no `navigator.permissions` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.permissions` access is not covered by U738 or by existing bans. No claim covers `document.adoptNode` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.permissions`. Script can access the Permissions API, which can contribute to permission queries. This preview does not access navigator.permissions. Accessing navigator.permissions is not permission to query or request permissions.

`navigator.permissions` stays outside Slice 1. A future proposal must separately name `document.adoptNode`. Do not treat U738 or ordinary navigator access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M830-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `permissions`.
- Add an inert fixture that reads `navigator.permissions` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `query` or `adoptNode` unless those names are added, and do not cover indirect paths.

M830-01 does not authorize checker or test edits, navigator.permissions access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `permissions` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no navigator.permissions-specific direct guard. `document.adoptNode` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, navigator.permissions, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M830-01 remains owner-gated.

**Unit 830 result:** a distinct `navigator.permissions` boundary is documented. Do not implement M830-01 without owner approval.
