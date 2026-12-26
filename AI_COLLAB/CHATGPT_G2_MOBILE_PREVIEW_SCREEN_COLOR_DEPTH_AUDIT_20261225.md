# Unit 567 — screen.colorDepth boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `screen.colorDepth`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a color-depth read.

`screen.colorDepth` is the number of bits used for color. `screen.pixelDepth` was absent in an earlier scan of these pins and is not this property. U528 covered `devicePixelRatio`. An older orientation file is not this property. The preview does not read the screen's color depth.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`screen.colorDepth` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `colorDepth` pattern.
2. The test module has no colorDepth fixture. Not a test run.
3. The preview does not read `screen.colorDepth`.
4. `SECURITY.md` does not define a color-depth policy.

**VERIFIED:** no `colorDepth` guard, fixture, preview read, or SECURITY policy was found.

**INFERRED:** a future `screen.colorDepth` read is not covered by U528. No claim covers `screen.pixelDepth` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `screen.colorDepth`. The number is a fingerprint bit. It does not change the draft. This preview does not inspect the display. A color-depth read is not permission to fingerprint the screen.

`screen.colorDepth` stays outside Slice 1. A future proposal must separately name `pixelDepth`. Do not treat U528 as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M567-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `screen.colorDepth`.
- Add an inert fixture that reads `screen.colorDepth` and does not read `devicePixelRatio` or `screen.pixelDepth`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `pixelDepth` unless that name is added, and do not cover indirect paths.

M567-01 does not authorize checker or test edits, screen fingerprinting, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `colorDepth` absence.
- **INFERRED:** no colorDepth-specific direct guard. `pixelDepth` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, screen, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M567-01 remains owner-gated.

**Unit 567 result:** a distinct `screen.colorDepth` boundary is documented. Do not implement M567-01 without owner approval.
