# Unit 645 — visualViewport.offsetLeft boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `visualViewport.offsetLeft`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize an offset read.

`visualViewport.offsetLeft` is how far the visual viewport is shifted from the layout viewport. U602 covered `visualViewport.scale`. This property is the horizontal offset. The preview does not read it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`visualViewport.offsetLeft` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `offsetLeft` pattern on `visualViewport`. A bare `offsetLeft` on an element was not this property.
2. The test module has no visualViewport.offsetLeft fixture. Not a test run.
3. The preview does not read `visualViewport.offsetLeft`.
4. `SECURITY.md` does not define a visual-viewport offset policy.

**VERIFIED:** no `visualViewport.offsetLeft` guard, fixture, preview read, or SECURITY policy was found.

**INFERRED:** a future `visualViewport.offsetLeft` read is not covered by U602. No claim covers `offsetTop` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `visualViewport.offsetLeft`. On a phone, the offset moves when the keyboard or the pinch-zoom changes what is on screen. Script can learn that the user scrolled the visual viewport. This preview does not ask. An offset read is not permission to track that shift.

`visualViewport.offsetLeft` stays outside Slice 1. A future proposal must separately name `offsetTop`. Do not treat U602 as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M645-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `visualViewport.offsetLeft`.
- Add an inert fixture that reads `visualViewport.offsetLeft` and does not read `visualViewport.scale`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `offsetTop` unless that name is added, and do not cover indirect paths.

M645-01 does not authorize checker or test edits, viewport reads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `visualViewport.offsetLeft` absence.
- **INFERRED:** no offsetLeft-specific direct guard on the visual viewport. `offsetTop` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, viewport, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M645-01 remains owner-gated.

**Unit 645 result:** a distinct `visualViewport.offsetLeft` boundary is documented. Do not implement M645-01 without owner approval.
