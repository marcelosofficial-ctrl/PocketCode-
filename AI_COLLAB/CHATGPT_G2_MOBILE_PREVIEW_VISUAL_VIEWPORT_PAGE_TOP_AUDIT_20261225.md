# Unit 662 — visualViewport.pageTop boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `visualViewport.pageTop`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a page-offset read.

`visualViewport.pageTop` is the visual viewport's offset from the top of the layout viewport, in CSS pixels, including pinch-zoom. U650 covered `offsetTop`. This property is `pageTop`. The preview does not read it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`visualViewport.pageTop` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `pageTop` pattern.
2. The test module has no visualViewport.pageTop fixture. Not a test run.
3. The preview does not read `visualViewport.pageTop`.
4. `SECURITY.md` does not define a pageTop policy.

**VERIFIED:** no `pageTop` guard, fixture, preview read, or SECURITY policy was found.

**INFERRED:** a future `visualViewport.pageTop` read is not covered by U650. No claim covers `pageLeft` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `visualViewport.pageTop`. It reports where the visible area sits after scroll and zoom. Script can follow the user's place in a long draft. This preview does not ask. A pageTop read is not permission to track that position.

`visualViewport.pageTop` stays outside Slice 1. A future proposal must separately name `pageLeft`. Do not treat U650 as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M662-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `visualViewport.pageTop`.
- Add an inert fixture that reads `visualViewport.pageTop` and does not read `visualViewport.offsetTop`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `pageLeft` unless that name is added, and do not cover indirect paths.

M662-01 does not authorize checker or test edits, viewport reads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `pageTop` absence.
- **INFERRED:** no pageTop-specific direct guard. `pageLeft` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, viewport, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M662-01 remains owner-gated.

**Unit 662 result:** a distinct `visualViewport.pageTop` boundary is documented. Do not implement M662-01 without owner approval.
