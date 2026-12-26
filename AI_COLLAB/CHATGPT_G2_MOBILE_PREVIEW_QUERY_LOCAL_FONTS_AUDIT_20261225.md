# Unit 616 — queryLocalFonts boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `queryLocalFonts`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a local-font query.

`window.queryLocalFonts()` returns the fonts installed on the device. U536 covered `document.fonts`, which is the font set used by the document. This method lists fonts on the machine. The preview does not query them.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`queryLocalFonts` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `queryLocalFonts` pattern.
2. The test module has no queryLocalFonts fixture. Not a test run.
3. The preview does not call `queryLocalFonts`.
4. `SECURITY.md` does not define a local-font policy.

**VERIFIED:** no `queryLocalFonts` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `queryLocalFonts()` call is not covered by U536. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `queryLocalFonts`. The font list can identify the device and can reveal software the user installed. This preview does not ask. A local-font query is not permission to list the machine's fonts.

`queryLocalFonts` stays outside Slice 1. A future proposal must separately name `document.fonts`. Do not treat U536 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M616-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `queryLocalFonts`.
- Add an inert fixture that calls `queryLocalFonts` and does not read `document.fonts`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M616-01 does not authorize checker or test edits, font enumeration, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `queryLocalFonts` absence.
- **INFERRED:** no queryLocalFonts-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, fonts, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M616-01 remains owner-gated.

**Unit 616 result:** a distinct `queryLocalFonts` boundary is documented. Do not implement M616-01 without owner approval.
