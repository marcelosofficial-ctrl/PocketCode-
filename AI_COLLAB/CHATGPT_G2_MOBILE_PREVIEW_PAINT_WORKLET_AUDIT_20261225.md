# Unit 688 — CSS.paintWorklet boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `CSS.paintWorklet`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a paint worklet.

`CSS.paintWorklet.addModule(url)` loads a painter that draws CSS images off the page thread. U667 covered `AudioWorklet`. The checker forbids `Worker(`, which is not this name. The preview does not add a paint worklet.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`paintWorklet` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `paintWorklet` pattern. It does forbid `Worker(`.
2. The test module has no paintWorklet fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `CSS.paintWorklet` use.
4. `SECURITY.md` does not define a paint-worklet policy.

**VERIFIED:** no `paintWorklet` guard, fixture, preview use, or SECURITY policy was found. The `Worker(` ban does not spell `paintWorklet`.

**INFERRED:** a future `CSS.paintWorklet.addModule` call is not covered by U667 or the `Worker(` ban. No claim covers `layoutWorklet` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `CSS.paintWorklet`. A module can paint behind or over the draft, outside the page script. This preview does not load a painter. A paint worklet is not permission to draw from another thread.

`CSS.paintWorklet` stays outside Slice 1. A future proposal must separately name `layoutWorklet`. Do not treat U667 as this object.

Upstream specification and browser support were **NOT RESEARCHED**.

## M688-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `paintWorklet`.
- Add an inert fixture that reads `CSS.paintWorklet` and does not read `AudioWorklet` or call `Worker(`.
- Keep the existing `Worker(` ban.
- State that lexical checks do not cover `layoutWorklet` unless that name is added, and do not cover indirect paths.

M688-01 does not authorize checker or test edits, paint worklets, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `paintWorklet` absence; the `Worker(` ban exists.
- **INFERRED:** no paintWorklet-specific direct guard. `layoutWorklet` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, paint, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M688-01 remains owner-gated.

**Unit 688 result:** a distinct `CSS.paintWorklet` boundary is documented. Do not implement M688-01 without owner approval.
