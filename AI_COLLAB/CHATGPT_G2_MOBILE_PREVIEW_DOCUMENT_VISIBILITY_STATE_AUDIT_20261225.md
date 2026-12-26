# Unit 432 — document.visibilityState boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `visibilityState`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize page-visibility queries.

`document.visibilityState` returns "visible", "hidden", or other values indicating whether the page is visible. It is part of the Page Visibility API. Distinct from ordinary focus listeners used for arbitration. Older non-sequential files exist under other unit numbers; this is the sequential unit. The checker's bans do not name this property. `visibilitychange` was not this unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`visibilityState` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `visibilityState` pattern.
2. The test module has no visibilityState fixture. Not a test run.
3. The preview does not query visibility state. It uses focusin and pointerdown for arbitration.
4. `SECURITY.md` does not define a visibility-state policy.

**VERIFIED:** no visibilityState guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.visibilityState` read in inline script is not covered by existing bans. No claim covers the `visibilitychange` event.

## Boundary and threat considerations

The relevant surface is reading page visibility. The preview is a static intake page with no need for visibility polling. A scripted read is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. Visibility can be used for activity detection the intake design does not require.

visibilityState stays outside Slice 1. A future proposal must separately name why visibility status would be required. Do not treat the existing focus arbitration as this property.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M432-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `visibilityState`.
- Add an inert fixture that reads `document.visibilityState` and does not listen for `visibilitychange`.
- Keep a positive control that the existing focus arbitration remains allowed.
- State that lexical checks do not cover the `visibilitychange` event unless that unit is added.

M432-01 does not authorize checker or test edits, visibility queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `visibilityState` absence.
- **INFERRED:** no visibilityState-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M432-01 remains owner-gated.

**Unit 432 result:** a distinct `document.visibilityState` boundary is documented. Do not implement M432-01 without owner approval.
