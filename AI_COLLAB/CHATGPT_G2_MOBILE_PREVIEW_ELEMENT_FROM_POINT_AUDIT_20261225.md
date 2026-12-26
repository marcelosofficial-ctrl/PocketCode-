# Unit 478 — elementFromPoint boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `elementFromPoint`. `elementFromPoint` and `elementsFromPoint` are absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize hit-testing the page.

`document.elementFromPoint(x, y)` returns the topmost element at a point. `elementsFromPoint` returns the stack. U469 covered `getBoundingClientRect`, which measures a box. This method asks what is under a coordinate. `caretPositionFromPoint` was absent in the same scan and is not this method.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`elementFromPoint`, `elementsFromPoint`, and `caretPositionFromPoint` were re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `elementFromPoint` pattern.
2. The test module has no elementFromPoint fixture. Not a test run.
3. The preview does not hit-test a coordinate. It uses element ids.
4. `SECURITY.md` does not define a hit-test policy.

**VERIFIED:** no `elementFromPoint` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `elementFromPoint` call is not covered by U469. No claim covers `caretPositionFromPoint` as a completed unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `elementFromPoint`. Script can discover which control sits under a point, including a control added later. That can drive a click on the wrong element or read which overlay is on top. This preview does not need hit-testing. A coordinate lookup is not permission to retarget user actions.

`elementFromPoint` stays outside Slice 1. A future proposal must separately name `elementsFromPoint` and caret hit-testing. Do not treat U469 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M478-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `elementFromPoint`.
- Add an inert fixture that calls `elementFromPoint` and does not call `getBoundingClientRect`.
- Keep a positive control that id lookups in the current preview remain allowed.
- State that lexical checks do not cover `elementsFromPoint` unless that name is added, and do not cover indirect paths.

M478-01 does not authorize checker or test edits, hit-testing, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `elementFromPoint` and `elementsFromPoint` absence.
- **INFERRED:** no elementFromPoint-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, hit-testing, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M478-01 remains owner-gated.

**Unit 478 result:** a distinct `elementFromPoint` boundary is documented. Do not implement M478-01 without owner approval.
