# Unit 398 — scheduler.yield boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `scheduler.yield`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize yielding the main thread through the scheduler.

`scheduler.yield()` returns a promise that resumes after the browser has had a chance to handle higher-priority work. It is part of the same scheduling family as U270 `scheduler.postTask`, but it is not `postTask`. U270 found no `scheduler.` pattern at all. This unit is the yield method specifically.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`scheduler.yield` was re-scanned across those bytes on 2026-12-25. `postTask` remains absent as well.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `scheduler.yield` pattern and no `scheduler.` pattern.
2. The test module has no yield fixture. Not a test run.
3. The preview does not call `scheduler.yield`. Its handlers run to completion inside the click.
4. `SECURITY.md` does not define a scheduler-yield policy.

**VERIFIED:** no `scheduler.yield` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `await scheduler.yield()` in inline script is not covered by a yield-specific prohibition. U270 did not add a ban. If the continuation also mentioned `runButton`, that separate rule could still reject it. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `scheduler.yield()`. It lets a long task pause so the page can paint, then continue. For this preview, the risk is not a frozen screen. It is a way to keep working through the draft across turns while the Run control stays disabled. A browser yield is not permission to process the draft.

`scheduler.yield` stays outside Slice 1. A future proposal must separately name what runs after the yield. Do not treat U270 as an existing ban.

Upstream specification and browser support were **NOT RESEARCHED**.

## M398-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `scheduler.yield`.
- Add an inert fixture that yields and does not call `postTask` or mention `runButton`.
- Keep a positive control that the existing click handlers remain allowed.
- State that lexical checks do not cover indirect paths.

M398-01 does not authorize checker or test edits, yielding, draft execution, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `scheduler.yield` absence.
- **INFERRED:** no yield-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, scheduler, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M398-01 remains owner-gated.

**Unit 398 result:** a distinct `scheduler.yield` boundary is documented. Do not implement M398-01 without owner approval.
