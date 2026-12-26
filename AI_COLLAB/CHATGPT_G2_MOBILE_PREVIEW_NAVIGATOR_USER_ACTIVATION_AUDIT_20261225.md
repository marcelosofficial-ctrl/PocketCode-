# Unit 486 — navigator.userActivation boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not access `navigator.userActivation`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize user-activation queries.

`navigator.userActivation` returns a UserActivation object indicating whether the page has transient or sticky user activation. It is part of the User Activation API. Distinct from ordinary click handlers. The checker's bans do not name this property. The preview does not query user activation.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.userActivation` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `userActivation` pattern.
2. The test module has no userActivation fixture. Not a test run.
3. The preview does not query user activation. It uses ordinary click handlers.
4. `SECURITY.md` does not define a userActivation policy.

**VERIFIED:** no userActivation guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.userActivation` access in inline script is not covered by existing bans. No claim covers ordinary click handlers.

## Boundary and threat considerations

The relevant surface is querying user activation state. The preview is a static intake page with no need for activation status. A scripted query is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. userActivation can reveal whether a gesture is active the intake design does not require.

navigator.userActivation stays outside Slice 1. A future proposal must separately name why user-activation status would be required. Do not treat ordinary click handlers as this property.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M486-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `userActivation`.
- Add an inert fixture that accesses `navigator.userActivation` and does not use ordinary click handlers.
- Keep a positive control that ordinary click handlers remain allowed.
- State that lexical checks do not cover ordinary click handlers unless that unit is added.

M486-01 does not authorize checker or test edits, userActivation, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `userActivation` absence.
- **INFERRED:** no userActivation-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M486-01 remains owner-gated.

**Unit 486 result:** a distinct `navigator.userActivation` boundary is documented. Do not implement M486-01 without owner approval.
