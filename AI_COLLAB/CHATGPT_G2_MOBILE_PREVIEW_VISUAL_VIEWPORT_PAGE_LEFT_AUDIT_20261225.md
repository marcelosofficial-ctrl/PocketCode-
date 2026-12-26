# Unit 666 — visualViewport.pageLeft boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `visualViewport.pageLeft`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a page-offset read.

`visualViewport.pageLeft` is the visual viewport's offset from the left of the layout viewport. U662 covered `pageTop`. U645 covered `offsetLeft`. This property is `pageLeft`. The preview does not read it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`pageLeft` was re-checked against these unchanged pins on 2026-12-26. Live HEAD before this batch was `8b7c13d70a999e75f2f473e489a4c0d62c47a3c5`. The checker was re-read this session and does not name `pageLeft`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `pageLeft` pattern.
2. The test module has no visualViewport.pageLeft fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `visualViewport.pageLeft` read.
4. `SECURITY.md` does not define a pageLeft policy.

**VERIFIED:** no `pageLeft` guard, fixture, preview read, or SECURITY policy was found on these pins.

**INFERRED:** a future `visualViewport.pageLeft` read is not covered by U662 or U645. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `visualViewport.pageLeft`. It reports the horizontal place of the visible area after scroll and zoom. Script can follow where the user is in a wide draft. This preview does not ask. A pageLeft read is not permission to track that position.

`visualViewport.pageLeft` stays outside Slice 1. A future proposal must keep it separate from `pageTop`. Do not treat U662 as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M666-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `visualViewport.pageLeft`.
- Add an inert fixture that reads `visualViewport.pageLeft` and does not read `visualViewport.pageTop`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M666-01 does not authorize checker or test edits, viewport reads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `pageLeft` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no pageLeft-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, viewport, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M666-01 remains owner-gated.

**Unit 666 result:** a distinct `visualViewport.pageLeft` boundary is documented. Do not implement M666-01 without owner approval.
