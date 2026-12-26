# Unit 698 — history.back boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `history.back`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a history back step.

`history.back()` goes to the previous session-history entry. U693 covered `navigation.traverseTo`, which jumps to a named key. This method is one step back. The preview does not call it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`history.back` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `history.back` pattern.
2. The test module has no history.back fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `history.back` call.
4. `SECURITY.md` does not define a history.back policy.

**VERIFIED:** no `history.back` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `history.back()` call is not covered by U693. No claim covers `history.forward` or `history.go` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `history.back`. Script can leave the current preview entry without a user tap on the back button. This preview does not move history. A back call is not permission to leave the page.

`history.back` stays outside Slice 1. A future proposal must separately name `history.forward`. Do not treat U693 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M698-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `history.back`.
- Add an inert fixture that calls `history.back` and does not call `navigation.traverseTo` or `history.forward`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `history.forward` unless that name is added, and do not cover indirect paths.

M698-01 does not authorize checker or test edits, history moves, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `history.back` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no history.back-specific direct guard. `history.forward` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, history, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M698-01 remains owner-gated.

**Unit 698 result:** a distinct `history.back` boundary is documented. Do not implement M698-01 without owner approval.
