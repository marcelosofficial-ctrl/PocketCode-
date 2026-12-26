# Unit 694 — CSS.layoutWorklet boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `CSS.layoutWorklet`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a layout worklet.

`CSS.layoutWorklet.addModule(url)` loads a custom layout that runs off the page thread. U688 covered `CSS.paintWorklet`. The checker forbids `Worker(`, which is not this name. The preview does not add a layout worklet.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`layoutWorklet` was re-checked against these unchanged pins on 2026-12-26. Live HEAD before this batch was `644de86b84508b3c44f9f2167ac2d818822cefe5`. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `layoutWorklet` pattern. It does forbid `Worker(`.
2. The test module has no layoutWorklet fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `CSS.layoutWorklet` use.
4. `SECURITY.md` does not define a layout-worklet policy.

**VERIFIED:** no `layoutWorklet` guard, fixture, preview use, or SECURITY policy was found. The `Worker(` ban does not spell `layoutWorklet`.

**INFERRED:** a future `CSS.layoutWorklet.addModule` call is not covered by U688 or the `Worker(` ban. No claim covers `animationWorklet` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `CSS.layoutWorklet`. A module can decide where the draft is placed, including moving it off screen, outside the page script. This preview does not load a custom layout. A layout worklet is not permission to place boxes from another thread.

`CSS.layoutWorklet` stays outside Slice 1. A future proposal must separately name `animationWorklet`. Do not treat U688 as this object.

Upstream specification and browser support were **NOT RESEARCHED**.

## M694-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `layoutWorklet`.
- Add an inert fixture that reads `CSS.layoutWorklet` and does not read `CSS.paintWorklet` or call `Worker(`.
- Keep the existing `Worker(` ban.
- State that lexical checks do not cover `animationWorklet` unless that name is added, and do not cover indirect paths.

M694-01 does not authorize checker or test edits, layout worklets, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `layoutWorklet` absence; the `Worker(` ban exists.
- **INFERRED:** no layoutWorklet-specific direct guard. `animationWorklet` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, layout, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M694-01 remains owner-gated.

**Unit 694 result:** a distinct `CSS.layoutWorklet` boundary is documented. Do not implement M694-01 without owner approval.
