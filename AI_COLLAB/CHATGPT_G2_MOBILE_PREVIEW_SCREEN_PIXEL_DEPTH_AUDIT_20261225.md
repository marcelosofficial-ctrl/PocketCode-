# Unit 572 — screen.pixelDepth boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not access `screen.pixelDepth`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize pixel-depth queries.

`screen.pixelDepth` returns the bit depth of the screen. It is part of the Screen API. Distinct from U567 `screen.colorDepth`. The checker's bans do not name this property. The preview does not query screen.pixelDepth.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`screen.pixelDepth` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `pixelDepth` pattern.
2. The test module has no pixelDepth fixture. Not a test run.
3. The preview does not query screen.pixelDepth. Layout is static.
4. `SECURITY.md` does not define a pixelDepth policy.

**VERIFIED:** no pixelDepth guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `screen.pixelDepth` access in inline script is not covered by existing bans or by U567. No claim covers colorDepth.

## Boundary and threat considerations

The relevant surface is querying screen bit depth. The preview is a static intake page with no need for pixel-depth detection. A scripted query is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. pixelDepth can fingerprint display capabilities the intake design does not require.

screen.pixelDepth stays outside Slice 1. A future proposal must separately name why pixel-depth detection would be required. Do not treat U567 as this property.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M572-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `pixelDepth`.
- Add an inert fixture that accesses `screen.pixelDepth` and does not use colorDepth.
- Keep a positive control that ordinary layout remains allowed.
- State that lexical checks do not cover colorDepth unless that unit is considered.

M572-01 does not authorize checker or test edits, pixelDepth, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `pixelDepth` absence.
- **INFERRED:** no pixelDepth-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M572-01 remains owner-gated.

**Unit 572 result:** a distinct `screen.pixelDepth` boundary is documented. Do not implement M572-01 without owner approval.
