# Unit 601 — document.evaluate boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `document.evaluate`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize XPath evaluation.

`document.evaluate(xpath, context)` evaluates an XPath expression against the document. It is part of the DOM XPath API. Distinct from ordinary querySelector. The checker's bans do not name this method. The preview does not call document.evaluate. An older file with a similar name may exist; this is the sequential unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.evaluate` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `evaluate(` pattern for XPath.
2. The test module has no document.evaluate fixture. Not a test run.
3. The preview does not call document.evaluate. DOM access is ordinary querySelector.
4. `SECURITY.md` does not define a document.evaluate policy.

**VERIFIED:** no document.evaluate guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.evaluate(...)` call in inline script is not covered by existing bans. No claim covers querySelector.

## Boundary and threat considerations

The relevant surface is evaluating XPath expressions. The preview is a static intake page with no need for XPath. A scripted evaluate is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. document.evaluate can query complex node sets the intake design does not require.

document.evaluate stays outside Slice 1. A future proposal must separately name why XPath evaluation would be required. Do not treat querySelector as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M601-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `document.evaluate`.
- Add an inert fixture that calls `document.evaluate` and does not use querySelector.
- Keep a positive control that ordinary querySelector remains allowed.
- State that lexical checks do not cover querySelector unless that unit is added.

M601-01 does not authorize checker or test edits, XPath evaluation, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `document.evaluate` absence.
- **INFERRED:** no document.evaluate-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M601-01 remains owner-gated.

**Unit 601 result:** a distinct `document.evaluate` boundary is documented. Do not implement M601-01 without owner approval.
