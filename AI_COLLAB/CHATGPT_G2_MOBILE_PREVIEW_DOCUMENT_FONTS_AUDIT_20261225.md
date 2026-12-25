# Unit 304 — document.fonts boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the FontFaceSet API. `document.fonts` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize font loading or inspection.

`document.fonts` lets script check, load, or observe font faces. That can trigger network activity or alter text rendering after static checks have passed. It is distinct from the static CSS font stack and from the existing external-asset bans.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `document.fonts` was re-scanned on 2026-12-25 and remains absent. The external-asset bans do not cover this API.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `document.fonts` or `FontFace` pattern. The checker bans external links and images. Those checks read the file text. They do not watch font operations performed later.
2. The test module has no document.fonts fixture. Not a test run.
3. The preview script does not access `document.fonts`.
4. `SECURITY.md` does not define a font-loading policy.

**VERIFIED:** no `document.fonts` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.fonts.load(...)` call in inline script is not covered by a font-API prohibition. The existing external-asset bans can still fail if those patterns appear in the source text. No claim covers CSS `@font-face` or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.fonts.load`, `check`, or `add`. A script can request a font that causes a network fetch. The preview's safety argument depends on no external network activity beyond the initial page load.

FontFaceSet access stays outside Slice 1. A future proposal must separately name which font operations are allowed and how the no-network boundary remains in force. Do not treat the external-asset bans as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M304-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `document.fonts` or `FontFace`.
- Add an inert fixture that calls `document.fonts.check` without loading.
- Keep a positive control that the existing external-asset bans remain in force.
- State that lexical checks do not cover CSS `@font-face` or indirect paths.

M304-01 does not authorize checker or test edits, font loading, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `document.fonts` absence.
- **INFERRED:** no font-API-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, fonts, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M304-01 remains owner-gated.

**Unit 304 result:** a distinct `document.fonts` boundary is documented. Do not implement M304-01 without owner approval.
