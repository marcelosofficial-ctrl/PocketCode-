# Unit 522 — caretPositionFromPoint boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `caretPositionFromPoint`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a caret hit-test.

`document.caretPositionFromPoint(x, y)` returns the text position under a point. U478 covered `elementFromPoint`, which returns an element. This method returns a caret offset. `caretRangeFromPoint` was absent in an earlier scan of these pins and is not this method.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`caretPositionFromPoint` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `caretPositionFromPoint` pattern.
2. The test module has no caretPositionFromPoint fixture. Not a test run.
3. The preview does not map a point to a caret.
4. `SECURITY.md` does not define a caret-hit-test policy.

**VERIFIED:** no `caretPositionFromPoint` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `caretPositionFromPoint` call is not covered by U478. No claim covers `caretRangeFromPoint` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `caretPositionFromPoint`. A point from a touch or a pointer can be turned into an offset in the draft. That can move the caret or read which character is under the finger. This preview does not do that. A caret hit-test is not permission to map touches onto the draft.

`caretPositionFromPoint` stays outside Slice 1. A future proposal must separately name `caretRangeFromPoint`. Do not treat U478 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M522-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `caretPositionFromPoint`.
- Add an inert fixture that calls `caretPositionFromPoint` and does not call `elementFromPoint`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `caretRangeFromPoint` unless that name is added, and do not cover indirect paths.

M522-01 does not authorize checker or test edits, caret hit-testing, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `caretPositionFromPoint` absence.
- **INFERRED:** no caretPositionFromPoint-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, caret, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M522-01 remains owner-gated.

**Unit 522 result:** a distinct `caretPositionFromPoint` boundary is documented. Do not implement M522-01 without owner approval.
