# Unit 536 — document.fonts boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not access `document.fonts`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize FontFaceSet access.

`document.fonts` returns a FontFaceSet for loading and querying fonts. It is part of the CSS Font Loading API. Distinct from ordinary CSS font-family. The checker's bans do not name this property. The preview does not access document.fonts. An older file with a similar name may exist; this is the sequential unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.fonts` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `document.fonts` pattern.
2. The test module has no document.fonts fixture. Not a test run.
3. The preview does not access document.fonts. Fonts are ordinary CSS.
4. `SECURITY.md` does not define a document.fonts policy.

**VERIFIED:** no document.fonts guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.fonts` access in inline script is not covered by existing bans. No claim covers CSS font-family.

## Boundary and threat considerations

The relevant surface is the FontFaceSet for dynamic font loading. The preview is a static intake page with no need for runtime font loading. A scripted access is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. document.fonts can load external fonts the intake design does not require.

document.fonts stays outside Slice 1. A future proposal must separately name why FontFaceSet access would be required. Do not treat ordinary CSS as this property.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M536-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `document.fonts`.
- Add an inert fixture that accesses `document.fonts` and does not use CSS font-family.
- Keep a positive control that ordinary CSS remains allowed.
- State that lexical checks do not cover CSS font-family unless that unit is added.

M536-01 does not authorize checker or test edits, document.fonts, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `document.fonts` absence.
- **INFERRED:** no document.fonts-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M536-01 remains owner-gated.

**Unit 536 result:** a distinct `document.fonts` boundary is documented. Do not implement M536-01 without owner approval.
