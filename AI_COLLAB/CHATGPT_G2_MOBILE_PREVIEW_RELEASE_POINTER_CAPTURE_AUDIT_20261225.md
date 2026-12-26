# Unit 450 — releasePointerCapture boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `releasePointerCapture`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize pointer-capture releases.

`element.releasePointerCapture(pointerId)` releases pointer capture. It is the release side of the Pointer Events API. Distinct from U449 `setPointerCapture` and U430 `requestPointerLock`. The checker's bans do not name this method. The preview uses ordinary pointerdown for arbitration.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`releasePointerCapture` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `releasePointerCapture` pattern.
2. The test module has no releasePointerCapture fixture. Not a test run.
3. The preview does not release pointer capture. It uses ordinary pointerdown for arbitration.
4. `SECURITY.md` does not define a releasePointerCapture policy.

**VERIFIED:** no releasePointerCapture guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `element.releasePointerCapture(...)` call in inline script is not covered by existing bans or by U449. No claim covers `setPointerCapture`.

## Boundary and threat considerations

The relevant surface is releasing pointer capture. The preview is a static intake page with no need for exclusive pointer capture. A scripted release is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. Pointer capture is a mode the intake design does not require.

releasePointerCapture stays outside Slice 1. A future proposal must separately name why a pointer-capture release would be required. Do not treat U449 or ordinary pointer events as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M450-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `releasePointerCapture`.
- Add an inert fixture that calls `releasePointerCapture` and does not call `setPointerCapture`.
- Keep a positive control that ordinary pointerdown arbitration remains allowed.
- State that lexical checks do not cover `setPointerCapture` unless that unit is considered.

M450-01 does not authorize checker or test edits, pointer-capture releases, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `releasePointerCapture` absence.
- **INFERRED:** no releasePointerCapture-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M450-01 remains owner-gated.

**Unit 450 result:** a distinct `releasePointerCapture` boundary is documented. Do not implement M450-01 without owner approval.
