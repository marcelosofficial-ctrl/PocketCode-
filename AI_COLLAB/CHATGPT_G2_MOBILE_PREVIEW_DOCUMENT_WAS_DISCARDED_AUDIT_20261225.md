# Unit 420 — document.wasDiscarded boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `wasDiscarded`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize discarded-document queries.

`document.wasDiscarded` is a read-only boolean indicating whether the document was discarded by the browser (for example, after a back-forward cache eviction or memory pressure). It is distinct from U416 `document.prerendering`. The checker's bans do not name this property.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`wasDiscarded` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `wasDiscarded` pattern.
2. The test module has no wasDiscarded fixture. Not a test run.
3. The preview does not query discarded state. The draft stays in the textarea until the page is actually left.
4. `SECURITY.md` does not define a wasDiscarded policy.

**VERIFIED:** no wasDiscarded guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.wasDiscarded` read in inline script is not covered by existing bans. No claim covers bfcache or memory-pressure events.

## Boundary and threat considerations

The relevant surface is reading whether the document was discarded. The preview's contract is that the draft exists only in the current page session. A scripted read is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. Discarded state is a browser-managed lifecycle signal the intake design does not require.

wasDiscarded stays outside Slice 1. A future proposal must separately name why discarded status would be required. Do not treat absence of other document properties as this one.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M420-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `wasDiscarded`.
- Add an inert fixture that reads `document.wasDiscarded` and does not call other banned APIs.
- Keep a positive control that ordinary `textContent` updates remain allowed.
- State that lexical checks do not cover bfcache events or indirect paths.

M420-01 does not authorize checker or test edits, discarded queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `wasDiscarded` absence.
- **INFERRED:** no wasDiscarded-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M420-01 remains owner-gated.

**Unit 420 result:** a distinct `document.wasDiscarded` boundary is documented. Do not implement M420-01 without owner approval.
