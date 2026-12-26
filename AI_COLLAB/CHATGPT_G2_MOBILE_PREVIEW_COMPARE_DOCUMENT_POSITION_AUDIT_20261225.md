# Unit 530 — compareDocumentPosition boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `compareDocumentPosition`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize document-position comparisons.

`node.compareDocumentPosition(other)` returns a bitmask describing the position of the other node relative to this node. It is part of the Node API. Distinct from ordinary contains. The checker's bans do not name this method. The preview does not compare document positions.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`compareDocumentPosition` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `compareDocumentPosition` pattern.
2. The test module has no compareDocumentPosition fixture. Not a test run.
3. The preview does not compare document positions. DOM access is ordinary.
4. `SECURITY.md` does not define a compareDocumentPosition policy.

**VERIFIED:** no compareDocumentPosition guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `node.compareDocumentPosition(...)` call in inline script is not covered by existing bans. No claim covers contains.

## Boundary and threat considerations

The relevant surface is comparing the relative positions of two nodes. The preview is a static intake page with no need for document-position bitmasks. A scripted comparison is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. compareDocumentPosition can expose ancestry and order the intake design does not require.

compareDocumentPosition stays outside Slice 1. A future proposal must separately name why document-position comparisons would be required. Do not treat contains as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M530-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `compareDocumentPosition`.
- Add an inert fixture that calls `compareDocumentPosition` and does not use contains.
- Keep a positive control that ordinary DOM access remains allowed.
- State that lexical checks do not cover contains unless that unit is added.

M530-01 does not authorize checker or test edits, document-position comparisons, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `compareDocumentPosition` absence.
- **INFERRED:** no compareDocumentPosition-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M530-01 remains owner-gated.

**Unit 530 result:** a distinct `compareDocumentPosition` boundary is documented. Do not implement M530-01 without owner approval.
