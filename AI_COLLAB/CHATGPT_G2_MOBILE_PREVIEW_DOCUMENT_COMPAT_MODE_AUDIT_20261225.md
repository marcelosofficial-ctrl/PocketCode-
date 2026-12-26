# Unit 577 — document.compatMode boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not access `document.compatMode`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize compat-mode queries.

`document.compatMode` returns "CSS1Compat" or "BackCompat" indicating the rendering mode. It is part of the Document API. Distinct from ordinary doctype. The checker's bans do not name this property. The preview does not query document.compatMode.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.compatMode` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `compatMode` pattern.
2. The test module has no compatMode fixture. Not a test run.
3. The preview does not query document.compatMode. The doctype is ordinary.
4. `SECURITY.md` does not define a compatMode policy.

**VERIFIED:** no compatMode guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.compatMode` access in inline script is not covered by existing bans. No claim covers the doctype declaration.

## Boundary and threat considerations

The relevant surface is querying the rendering mode. The preview is a static intake page with no need for compat-mode detection. A scripted query is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. compatMode can expose quirks-mode status the intake design does not require.

document.compatMode stays outside Slice 1. A future proposal must separately name why compat-mode detection would be required. Do not treat the doctype as this property.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M577-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `compatMode`.
- Add an inert fixture that accesses `document.compatMode` and does not rely on the doctype.
- Keep a positive control that ordinary HTML remains allowed.
- State that lexical checks do not cover the doctype unless that unit is added.

M577-01 does not authorize checker or test edits, compatMode, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `compatMode` absence.
- **INFERRED:** no compatMode-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M577-01 remains owner-gated.

**Unit 577 result:** a distinct `document.compatMode` boundary is documented. Do not implement M577-01 without owner approval.
