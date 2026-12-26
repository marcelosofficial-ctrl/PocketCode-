# Unit 704 — history.forward boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `history.forward`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a history forward step.

`history.forward()` goes to the next session-history entry. U698 covered `history.back`, which goes one step back. This method is one step forward. The preview does not call it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`history.forward` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `history.forward` pattern.
2. The test module has no history.forward fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `history.forward` call.
4. `SECURITY.md` does not define a history.forward policy.

**VERIFIED:** no `history.forward` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `history.forward()` call is not covered by U698. No claim covers `history.go` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `history.forward`. Script can leave the current preview entry without a user tap on the forward button. This preview does not move history. A forward call is not permission to leave the page.

`history.forward` stays outside Slice 1. A future proposal must separately name `history.go`. Do not treat U698 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M704-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `history.forward`.
- Add an inert fixture that calls `history.forward` and does not call `history.back` or `navigation.traverseTo`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `history.go` unless that name is added, and do not cover indirect paths.

M704-01 does not authorize checker or test edits, history moves, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `history.forward` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no history.forward-specific direct guard. `history.go` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, history, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M704-01 remains owner-gated.

**Unit 704 result:** a distinct `history.forward` boundary is documented. Do not implement M704-01 without owner approval.
