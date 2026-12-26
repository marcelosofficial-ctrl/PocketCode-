# Unit 431 — exitFullscreen boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `exitFullscreen`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize fullscreen exits.

`document.exitFullscreen()` exits fullscreen mode. It is the exit side of the Fullscreen API. Distinct from U418 `fullscreenElement` (the read). The checker's bans do not name this method. `requestFullscreen` was not this unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`exitFullscreen` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `exitFullscreen` pattern.
2. The test module has no exitFullscreen fixture. Not a test run.
3. The preview does not exit fullscreen. Controls remain ordinary buttons and textareas.
4. `SECURITY.md` does not define a fullscreen-exit policy.

**VERIFIED:** no exitFullscreen guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.exitFullscreen()` call in inline script is not covered by existing bans or by U418. No claim covers `requestFullscreen`.

## Boundary and threat considerations

The relevant surface is exiting fullscreen. The preview is a static intake page with no need for fullscreen mode. A scripted exit is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. Fullscreen is a privileged mode the intake design does not require.

exitFullscreen stays outside Slice 1. A future proposal must separately name why a fullscreen exit would be required. Do not treat U418 as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M431-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `exitFullscreen`.
- Add an inert fixture that calls `exitFullscreen` and does not read `fullscreenElement`.
- Keep a positive control that ordinary `textContent` updates remain allowed.
- State that lexical checks do not cover `requestFullscreen` unless that unit is added.

M431-01 does not authorize checker or test edits, fullscreen exits, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `exitFullscreen` absence.
- **INFERRED:** no exitFullscreen-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M431-01 remains owner-gated.

**Unit 431 result:** a distinct `exitFullscreen` boundary is documented. Do not implement M431-01 without owner approval.
