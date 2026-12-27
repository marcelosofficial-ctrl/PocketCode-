# Unit 783 — pixelDepth boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `screen.pixelDepth`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize pixelDepth access.

`screen.pixelDepth` returns the pixel depth of the screen. It is distinct from U782 `screen.colorDepth`. The preview does not read the pixel depth.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`screen.pixelDepth` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `pixelDepth` pattern.
2. The test module has no pixelDepth fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `pixelDepth` use.
4. `SECURITY.md` does not define a pixelDepth policy.

**VERIFIED:** no `screen.pixelDepth` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `screen.pixelDepth` read is not covered by U782 or by existing bans. No claim covers `scrollX` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `screen.pixelDepth`. Script can read the pixel depth, which can contribute to fingerprinting. This preview does not read the pixel depth. Reading the pixel depth is not permission to adapt behavior or to fingerprint the screen.

`screen.pixelDepth` stays outside Slice 1. A future proposal must separately name `scrollX`. Do not treat U782 or ordinary screen access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M783-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `pixelDepth`.
- Add an inert fixture that reads `screen.pixelDepth` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `colorDepth` or `scrollX` unless those names are added, and do not cover indirect paths.

M783-01 does not authorize checker or test edits, pixelDepth access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `pixelDepth` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no pixelDepth-specific direct guard. `scrollX` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, pixelDepth, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M783-01 remains owner-gated.

**Unit 783 result:** a distinct `pixelDepth` boundary is documented. Do not implement M783-01 without owner approval.
