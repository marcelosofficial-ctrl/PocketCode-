# Unit 456 — importNode boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `importNode`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize importing a node from another document.

`document.importNode(node, deep)` copies a node into this document. It is used to adopt nodes from a template, a parsed document, or another frame. It is distinct from `appendChild`, which the preview may use for rows it created itself, and from U465 `contentWindow`. This unit does not inventory every DOM insertion method.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`importNode` was re-scanned across those bytes on 2026-12-25. `moveBefore` was also absent and is not this method.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `importNode` pattern.
2. The test module has no `importNode` fixture. Not a test run.
3. The preview does not import a node. File rows are created in this document and cleared with `replaceChildren`.
4. `SECURITY.md` does not define an importNode policy.

**VERIFIED:** no `importNode` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `document.importNode(node, true)` call is not covered by the `innerHTML` ban. No claim covers `adoptNode`, which was not this method, or indirect paths.

## Boundary and threat considerations

The relevant surface is `importNode`. A node from a parsed string or another frame can be copied into the live page, including elements the static checker did not see in the original file. The copy can then be appended. This preview builds its rows in place. Importing a node is not permission to bring outside markup into the page.

`importNode` stays outside Slice 1. A future proposal must separately name the source document and whether the copy may be appended. Do not treat `replaceChildren` as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M456-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `importNode`.
- Add an inert fixture that calls `importNode` and does not assign `innerHTML`.
- Keep a positive control that the existing `replaceChildren` clear remains allowed.
- State that lexical checks do not cover `adoptNode` unless that unit is added, and do not cover indirect paths.

M456-01 does not authorize checker or test edits, node import, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `importNode` absence.
- **INFERRED:** no importNode-specific direct guard. `adoptNode` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, DOM, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M456-01 remains owner-gated.

**Unit 456 result:** a distinct `importNode` boundary is documented. Do not implement M456-01 without owner approval.
