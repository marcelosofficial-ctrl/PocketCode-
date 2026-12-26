# Unit 600 — showModal boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `showModal`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize showModal.

`dialog.showModal()` displays a dialog as a modal. It is part of the HTML Dialog Element API. Distinct from ordinary show. The checker's bans do not name this method. The preview does not call showModal. An older file with a similar name may exist; this is the sequential unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`showModal` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `showModal` pattern.
2. The test module has no showModal fixture. Not a test run.
3. The preview does not call showModal. UI is ordinary.
4. `SECURITY.md` does not define a showModal policy.

**VERIFIED:** no showModal guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `dialog.showModal()` call in inline script is not covered by existing bans. No claim covers dialog.show.

## Boundary and threat considerations

The relevant surface is displaying a modal dialog. The preview is a static intake page with no need for the Dialog API. A scripted showModal is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. showModal can open modal overlays the intake design does not require.

showModal stays outside Slice 1. A future proposal must separately name why modal dialogs would be required. Do not treat dialog.show as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M600-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `showModal`.
- Add an inert fixture that calls `showModal` and does not call `dialog.show`.
- Keep a positive control that ordinary UI remains allowed.
- State that lexical checks do not cover dialog.show unless that unit is added.

M600-01 does not authorize checker or test edits, showModal, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `showModal` absence.
- **INFERRED:** no showModal-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M600-01 remains owner-gated.

**Unit 600 result:** a distinct `showModal` boundary is documented. Do not implement M600-01 without owner approval.
