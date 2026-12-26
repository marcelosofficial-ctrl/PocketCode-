# Unit 705 — history.go boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `history.go`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a relative history step.

`history.go(delta)` moves by a relative number of session-history entries. Positive goes forward; negative goes back. U698 covered `history.back`; U704 covered `history.forward`. This method is the relative form. The preview does not call it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`history.go` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `history.go` pattern.
2. The test module has no history.go fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `history.go` call.
4. `SECURITY.md` does not define a history.go policy.

**VERIFIED:** no `history.go` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `history.go(delta)` call is not covered by U698 or U704. No claim covers absolute traversal as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `history.go`. Script can leave the current preview entry by any relative offset without a user tap. This preview does not move history. A go call is not permission to leave the page.

`history.go` stays outside Slice 1. A future proposal must separately name absolute traversal. Do not treat U698 or U704 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M705-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `history.go`.
- Add an inert fixture that calls `history.go` and does not call `history.back` or `history.forward`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover absolute traversal unless that name is added, and do not cover indirect paths.

M705-01 does not authorize checker or test edits, history moves, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `history.go` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no history.go-specific direct guard. Absolute traversal was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, history, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M705-01 remains owner-gated.

**Unit 705 result:** a distinct `history.go` boundary is documented. Do not implement M705-01 without owner approval.
