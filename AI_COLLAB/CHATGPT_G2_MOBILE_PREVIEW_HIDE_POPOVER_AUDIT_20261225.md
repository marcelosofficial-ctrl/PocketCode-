# Unit 599 — hidePopover boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `hidePopover`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize hidePopover.

`element.hidePopover()` hides a popover element. It is part of the Popover API. Distinct from U598 `togglePopover` and U477 `showPopover`. The checker's bans do not name this method. The preview does not call hidePopover.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`hidePopover` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `hidePopover` pattern.
2. The test module has no hidePopover fixture. Not a test run.
3. The preview does not call hidePopover. UI is ordinary.
4. `SECURITY.md` does not define a hidePopover policy.

**VERIFIED:** no hidePopover guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `element.hidePopover()` call in inline script is not covered by existing bans or by U598/U477. No claim covers togglePopover.

## Boundary and threat considerations

The relevant surface is hiding a popover. The preview is a static intake page with no need for the Popover API. A scripted hidePopover is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. hidePopover can close overlays the intake design does not require.

hidePopover stays outside Slice 1. A future proposal must separately name why popover hiding would be required. Do not treat U598 or U477 as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M599-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `hidePopover`.
- Add an inert fixture that calls `hidePopover` and does not call `togglePopover`.
- Keep a positive control that ordinary UI remains allowed.
- State that lexical checks do not cover togglePopover unless that unit is considered.

M599-01 does not authorize checker or test edits, hidePopover, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `hidePopover` absence.
- **INFERRED:** no hidePopover-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M599-01 remains owner-gated.

**Unit 599 result:** a distinct `hidePopover` boundary is documented. Do not implement M599-01 without owner approval.
