# Unit 826 — navigator.userActivation boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.userActivation`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize navigator.userActivation access.

`navigator.userActivation` provides information about user activation state. It is distinct from U825 `performance.clearMeasures`. The preview does not access navigator.userActivation.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.userActivation` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `userActivation` pattern.
2. The test module has no navigator.userActivation fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `userActivation` use.
4. `SECURITY.md` does not define a navigator.userActivation policy.

**VERIFIED:** no `navigator.userActivation` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.userActivation` access is not covered by existing bans. No claim covers `document.currentScript` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.userActivation`. Script can query user activation state, which can contribute to interaction observations. This preview does not access navigator.userActivation. Accessing navigator.userActivation is not permission to gate privileged actions.

`navigator.userActivation` stays outside Slice 1. A future proposal must separately name `document.currentScript`. Do not treat ordinary navigator access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M826-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `userActivation`.
- Add an inert fixture that reads `navigator.userActivation` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `currentScript` unless that name is added, and do not cover indirect paths.

M826-01 does not authorize checker or test edits, navigator.userActivation access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `userActivation` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no navigator.userActivation-specific direct guard. `document.currentScript` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, navigator.userActivation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M826-01 remains owner-gated.

**Unit 826 result:** a distinct `navigator.userActivation` boundary is documented. Do not implement M826-01 without owner approval.
