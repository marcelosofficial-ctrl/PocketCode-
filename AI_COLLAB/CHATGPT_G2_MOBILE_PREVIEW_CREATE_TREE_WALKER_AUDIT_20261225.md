# Unit 529 — createTreeWalker boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `createTreeWalker`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize tree walkers.

`document.createTreeWalker(root, whatToShow)` creates a TreeWalker for traversing the DOM. It is part of the DOM Traversal API. Distinct from ordinary querySelector. The checker's bans do not name this method. The preview does not create tree walkers.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`createTreeWalker` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `createTreeWalker` pattern.
2. The test module has no createTreeWalker fixture. Not a test run.
3. The preview does not create tree walkers. DOM access is ordinary querySelector.
4. `SECURITY.md` does not define a createTreeWalker policy.

**VERIFIED:** no createTreeWalker guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.createTreeWalker(...)` call in inline script is not covered by existing bans. No claim covers querySelector.

## Boundary and threat considerations

The relevant surface is creating a TreeWalker for DOM traversal. The preview is a static intake page with no need for filtered DOM walking. A scripted tree walker is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. createTreeWalker can expose filtered node sequences the intake design does not require.

createTreeWalker stays outside Slice 1. A future proposal must separately name why a tree walker would be required. Do not treat querySelector as this method.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M529-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `createTreeWalker`.
- Add an inert fixture that calls `createTreeWalker` and does not use querySelector.
- Keep a positive control that ordinary querySelector remains allowed.
- State that lexical checks do not cover querySelector unless that unit is added.

M529-01 does not authorize checker or test edits, tree walkers, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `createTreeWalker` absence.
- **INFERRED:** no createTreeWalker-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M529-01 remains owner-gated.

**Unit 529 result:** a distinct `createTreeWalker` boundary is documented. Do not implement M529-01 without owner approval.
