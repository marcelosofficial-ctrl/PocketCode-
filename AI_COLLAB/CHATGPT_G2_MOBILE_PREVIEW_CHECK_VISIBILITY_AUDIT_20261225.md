# Unit 511 — checkVisibility boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `checkVisibility`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a visibility query.

`element.checkVisibility()` reports whether an element is visible, including checks for `content-visibility`, opacity, and being hidden. U469 covered `getBoundingClientRect`, which returns a box. This method returns a visibility answer. `getComputedStyle` was not this method.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`checkVisibility` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `checkVisibility` pattern.
2. The test module has no checkVisibility fixture. Not a test run.
3. The preview does not query element visibility.
4. `SECURITY.md` does not define a visibility-query policy.

**VERIFIED:** no `checkVisibility` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `element.checkVisibility()` call is not covered by U469. No claim covers `getComputedStyle` as this method, or indirect paths.

## Boundary and threat considerations

The relevant surface is `checkVisibility`. Script can learn whether the boundary text or the textarea is actually on screen. That can drive a later change, such as moving the text or waiting until the user is looking. This preview does not ask. A visibility query is not permission to detect that the boundary was covered or scrolled away.

`checkVisibility` stays outside Slice 1. A future proposal must separately name `getComputedStyle`. Do not treat U469 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M511-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `checkVisibility`.
- Add an inert fixture that calls `checkVisibility` and does not call `getBoundingClientRect`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `getComputedStyle` unless that name is added, and do not cover indirect paths.

M511-01 does not authorize checker or test edits, visibility queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `checkVisibility` absence.
- **INFERRED:** no checkVisibility-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, visibility, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M511-01 remains owner-gated.

**Unit 511 result:** a distinct `checkVisibility` boundary is documented. Do not implement M511-01 without owner approval.
