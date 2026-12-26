# Unit 466 — startViewTransition boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `startViewTransition`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize view transitions.

`document.startViewTransition(callback)` starts a view transition for DOM changes. It is part of the View Transitions API. Distinct from ordinary CSS transitions. The checker's bans do not name this method. The preview does not start view transitions. An older file with a similar name may exist; this is the sequential unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`startViewTransition` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `startViewTransition` pattern.
2. The test module has no startViewTransition fixture. Not a test run.
3. The preview does not start view transitions. DOM updates are ordinary textContent.
4. `SECURITY.md` does not define a startViewTransition policy.

**VERIFIED:** no startViewTransition guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.startViewTransition(...)` call in inline script is not covered by existing bans. No claim covers CSS transitions.

## Boundary and threat considerations

The relevant surface is starting a view transition. The preview is a static intake page with no need for animated DOM transitions. A scripted start is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. View transitions capture snapshots and can delay updates the intake design does not require.

startViewTransition stays outside Slice 1. A future proposal must separately name why a view transition would be required. Do not treat ordinary CSS as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M466-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `startViewTransition`.
- Add an inert fixture that calls `startViewTransition` and does not use CSS transitions.
- Keep a positive control that ordinary `textContent` updates remain allowed.
- State that lexical checks do not cover CSS transitions unless that unit is added.

M466-01 does not authorize checker or test edits, view transitions, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `startViewTransition` absence.
- **INFERRED:** no startViewTransition-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M466-01 remains owner-gated.

**Unit 466 result:** a distinct `startViewTransition` boundary is documented. Do not implement M466-01 without owner approval.
