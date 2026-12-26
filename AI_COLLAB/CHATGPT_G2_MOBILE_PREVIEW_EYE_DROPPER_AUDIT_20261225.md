# Unit 673 — EyeDropper boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `EyeDropper`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize an eye dropper.

`new EyeDropper().open()` lets the user pick a pixel color from the screen. U659 was not issued because a getDisplayMedia file already exists. This constructor returns a color, not a stream. The preview does not open an eye dropper.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`EyeDropper` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `EyeDropper` pattern.
2. The test module has no EyeDropper fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `EyeDropper` use.
4. `SECURITY.md` does not define an eye-dropper policy.

**VERIFIED:** no `EyeDropper` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new EyeDropper` call is not covered by a display-capture audit that does not spell this name. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `EyeDropper`. The picked color can come from another window, not only from this page. This preview does not pick colors. An eye dropper is not permission to sample the screen.

`EyeDropper` stays outside Slice 1. A future proposal must keep it separate from `getDisplayMedia`. Do not treat a color input as this constructor.

Upstream specification and browser support were **NOT RESEARCHED**.

## M673-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `EyeDropper`.
- Add an inert fixture that constructs an `EyeDropper` and does not call `getDisplayMedia`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M673-01 does not authorize checker or test edits, color picking, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `EyeDropper` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no EyeDropper-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, color, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M673-01 remains owner-gated.

**Unit 673 result:** a distinct `EyeDropper` boundary is documented. Do not implement M673-01 without owner approval.
