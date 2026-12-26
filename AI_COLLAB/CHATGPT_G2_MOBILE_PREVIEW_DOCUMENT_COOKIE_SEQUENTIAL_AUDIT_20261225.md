# Unit 470 — document.cookie boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not access `document.cookie`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize cookie access.

`document.cookie` gets or sets cookies associated with the document. It is part of the Document API. Distinct from any prior storage or cookie-store units. The checker's bans do not name this property. The preview does not access cookies. An older file with a similar name may exist; this is the sequential unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.cookie` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `document.cookie` pattern.
2. The test module has no document.cookie fixture. Not a test run.
3. The preview does not access document.cookie. The draft stays in the textarea.
4. `SECURITY.md` does not define a document.cookie policy.

**VERIFIED:** no document.cookie guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.cookie` access in inline script is not covered by existing bans. No claim covers Cookie Store API.

## Boundary and threat considerations

The relevant surface is reading or writing cookies. The preview is a static intake page with no need for cookie persistence. A scripted access is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. Cookies can persist across sessions and leak data the intake design does not require.

document.cookie stays outside Slice 1. A future proposal must separately name why cookie access would be required. Do not treat prior storage units as this property.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M470-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `document.cookie`.
- Add an inert fixture that accesses `document.cookie` and does not use Cookie Store API.
- Keep a positive control that ordinary `textContent` updates remain allowed.
- State that lexical checks do not cover Cookie Store API unless that unit is added.

M470-01 does not authorize checker or test edits, cookie access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `document.cookie` absence.
- **INFERRED:** no document.cookie-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M470-01 remains owner-gated.

**Unit 470 result:** a distinct `document.cookie` boundary is documented. Do not implement M470-01 without owner approval.
