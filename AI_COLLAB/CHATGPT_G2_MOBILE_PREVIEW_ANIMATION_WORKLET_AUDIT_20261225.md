# Unit 703 — CSS.animationWorklet boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `CSS.animationWorklet`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize an animation worklet.

`CSS.animationWorklet.addModule(url)` loads an animator that runs off the page thread. U694 covered `layoutWorklet` in this batch only if that file landed; U688 covered `paintWorklet`. The checker forbids `Worker(`, which is not this name. The preview does not add an animation worklet.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`animationWorklet` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `animationWorklet` pattern. It does forbid `Worker(`.
2. The test module has no animationWorklet fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `CSS.animationWorklet` use.
4. `SECURITY.md` does not define an animation-worklet policy.

**VERIFIED:** no `animationWorklet` guard, fixture, preview use, or SECURITY policy was found. The `Worker(` ban does not spell `animationWorklet`.

**INFERRED:** a future `CSS.animationWorklet.addModule` call is not covered by U688 or the `Worker(` ban. No claim covers `requestAnimationFrame` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `CSS.animationWorklet`. A module can keep animating, and sampling scroll or time, off the page thread. This preview does not load an animator. An animation worklet is not permission to run motion code off the page.

`CSS.animationWorklet` stays outside Slice 1. A future proposal must keep it separate from `paintWorklet` and `layoutWorklet`. Do not treat U688 as this object.

Upstream specification and browser support were **NOT RESEARCHED**.

## M703-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `animationWorklet`.
- Add an inert fixture that reads `CSS.animationWorklet` and does not read `CSS.paintWorklet` or call `Worker(`.
- Keep the existing `Worker(` ban.
- State that lexical checks do not cover indirect paths.

M703-01 does not authorize checker or test edits, animation worklets, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `animationWorklet` absence; the `Worker(` ban exists.
- **INFERRED:** no animationWorklet-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, animation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M703-01 remains owner-gated.

**Unit 703 result:** a distinct `CSS.animationWorklet` boundary is documented. Do not implement M703-01 without owner approval.
