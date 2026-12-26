# Unit 437 — visibilitychange boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not listen for `visibilitychange`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize visibility-change listeners.

The `visibilitychange` event fires when the page's visibility changes. It is part of the Page Visibility API. Distinct from U432 `visibilityState` and U434 `document.hidden`. The checker's bans do not name this event. The preview uses focusin and pointerdown for arbitration.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`visibilitychange` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `visibilitychange` pattern.
2. The test module has no visibilitychange fixture. Not a test run.
3. The preview does not listen for visibilitychange. It uses focusin and pointerdown for arbitration.
4. `SECURITY.md` does not define a visibilitychange policy.

**VERIFIED:** no visibilitychange guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `addEventListener("visibilitychange", ...)` in inline script is not covered by existing bans or by U432/U434. No claim covers other visibility paths.

## Boundary and threat considerations

The relevant surface is listening for visibility changes. The preview is a static intake page with no need for visibility events. A scripted listener is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. Visibility events can be used for activity detection the intake design does not require.

visibilitychange stays outside Slice 1. A future proposal must separately name why a visibility listener would be required. Do not treat U432, U434, or the existing focus arbitration as this event.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M437-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `visibilitychange`.
- Add an inert fixture that listens for `visibilitychange` and does not read `visibilityState`.
- Keep a positive control that the existing focus arbitration remains allowed.
- State that lexical checks do not cover the property reads unless those units are considered.

M437-01 does not authorize checker or test edits, visibility listeners, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `visibilitychange` absence.
- **INFERRED:** no visibilitychange-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M437-01 remains owner-gated.

**Unit 437 result:** a distinct `visibilitychange` boundary is documented. Do not implement M437-01 without owner approval.
