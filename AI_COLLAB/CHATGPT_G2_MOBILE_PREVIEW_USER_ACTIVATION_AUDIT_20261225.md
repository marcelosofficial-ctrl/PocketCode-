# Unit 610 — navigator.userActivation boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `navigator.userActivation`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a user-activation read.

`navigator.userActivation` reports whether the user has just acted (`isActive`) and whether they have acted in this document (`hasBeenActive`). U549 covered `isInputPending`, which asks whether input is waiting. This object is the activation state. The preview does not read it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.userActivation` was re-scanned across those bytes on 2026-12-26. Numbers U604–U609 were left unused because the previous handoff had queued other names.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `userActivation` pattern.
2. The test module has no userActivation fixture. Not a test run.
3. The preview does not read `navigator.userActivation`.
4. `SECURITY.md` does not define a user-activation policy.

**VERIFIED:** no `userActivation` guard, fixture, preview read, or SECURITY policy was found.

**INFERRED:** a future `navigator.userActivation` read is not covered by U549. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `userActivation`. Script can learn that a click or a key is still fresh, and it can save a later action for that window. This preview does not ask. A user-activation read is not permission to gate or to delay a privileged action.

`navigator.userActivation` stays outside Slice 1. A future proposal must separately name `isInputPending`. Do not treat U549 as this object.

Upstream specification and browser support were **NOT RESEARCHED**.

## M610-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `userActivation`.
- Add an inert fixture that reads `navigator.userActivation` and does not call `isInputPending`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M610-01 does not authorize checker or test edits, activation reads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `userActivation` absence.
- **INFERRED:** no userActivation-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, activation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M610-01 remains owner-gated.

**Unit 610 result:** a distinct `navigator.userActivation` boundary is documented. Do not implement M610-01 without owner approval.
