# Unit 631 — navigator.ink boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.ink`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize the Ink API.

`navigator.ink.requestPresenter()` asks for a presenter that can draw delegated ink ahead of the next pointer event. U523 covered `getPredictedEvents`. This object is the ink presenter. The preview does not request one.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.ink` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `navigator.ink` pattern.
2. The test module has no navigator.ink fixture. Not a test run.
3. The preview does not call `navigator.ink.requestPresenter`.
4. `SECURITY.md` does not define an ink policy.

**VERIFIED:** no `navigator.ink` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.ink.requestPresenter()` call is not covered by U523. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.ink`. Delegated ink draws a stroke before the page's own script handles the pointer. That can mark the screen, including over the draft, using the browser's ink path. This preview does not draw ink. An ink presenter is not permission to draw ahead of the pointer.

`navigator.ink` stays outside Slice 1. A future proposal must separately name `getPredictedEvents`. Do not treat U523 as this object.

Upstream specification and browser support were **NOT RESEARCHED**.

## M631-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `navigator.ink`.
- Add an inert fixture that calls `navigator.ink.requestPresenter` and does not call `getPredictedEvents`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M631-01 does not authorize checker or test edits, ink, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.ink` absence.
- **INFERRED:** no navigator.ink-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, ink, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M631-01 remains owner-gated.

**Unit 631 result:** a distinct `navigator.ink` boundary is documented. Do not implement M631-01 without owner approval.
