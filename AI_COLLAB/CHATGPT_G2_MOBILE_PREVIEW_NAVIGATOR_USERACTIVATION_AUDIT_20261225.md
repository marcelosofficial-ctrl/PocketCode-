# Unit 331 — navigator.userActivation boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `1ff989868592892d3d88c8b53d5dd3ff2f743968`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the User Activation API. `navigator.userActivation` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize activation queries.

`navigator.userActivation.hasBeenActive` or `.isActive` lets script query transient or sticky user activation. That can influence gated features after static checks have passed. It is distinct from ordinary click listeners and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `userActivation` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `userActivation` or `UserActivation` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch activation queries made later.
2. The test module has no userActivation fixture. Not a test run.
3. The preview script does not access `navigator.userActivation`.
4. `SECURITY.md` does not define a user-activation policy.

**VERIFIED:** no `navigator.userActivation` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.userActivation.isActive` or `.hasBeenActive` read in inline script is not covered by a user-activation prohibition. Existing click handlers do not cover this. No claim covers other activation paths.

## Boundary and threat considerations

The relevant surface is `navigator.userActivation`. A script can query whether the user has recently interacted. The preview's safety argument depends on no unexpected activation-state queries beyond the current page session.

User Activation stays outside Slice 1. A future proposal must separately name which activation queries may be used and how the no-telemetry boundary remains in force. Do not treat ordinary events as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M331-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `userActivation` or `UserActivation`.
- Add an inert fixture that checks for `navigator.userActivation` without querying.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other activation APIs or indirect paths.

M331-01 does not authorize checker or test edits, activation queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `userActivation` absence.
- **INFERRED:** no userActivation-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, userActivation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M331-01 remains owner-gated.

**Unit 331 result:** a distinct `navigator.userActivation` boundary is documented. Do not implement M331-01 without owner approval.
