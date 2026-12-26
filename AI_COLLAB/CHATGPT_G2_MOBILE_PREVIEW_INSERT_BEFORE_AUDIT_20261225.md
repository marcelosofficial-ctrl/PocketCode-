# Unit 479 — insertBefore boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `insertBefore`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize inserting a node before another node.

`parent.insertBefore(node, child)` inserts a live or new node at a chosen position. U457 covered `moveBefore`. U456 covered `importNode`. The preview clears the file list with `replaceChildren` and then appends rows it created. `insertBefore` is a different method.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | render-path checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`insertBefore` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. The checker has no `insertBefore` pattern. It requires `fileList.replaceChildren()` at the start of the render path.
2. The test module has no `insertBefore` fixture. Not a test run.
3. The preview does not call `insertBefore`.
4. `SECURITY.md` does not define an insertBefore policy.

**VERIFIED:** no `insertBefore` guard, fixture, preview call, or SECURITY policy was found. `replaceChildren` is present and required.

**INFERRED:** a future `insertBefore` call is not covered by the `replaceChildren` requirement or by U457. No claim covers `prepend` or `before`, which were not this method, or indirect paths.

## Boundary and threat considerations

The relevant surface is `insertBefore`. It can place a node ahead of the boundary text or inside a control the user did not expect. It does not parse HTML by itself. The node still has to come from somewhere. This preview does not reorder the page that way. Inserting before a sibling is not permission to rearrange the boundary.

`insertBefore` stays outside Slice 1. A future proposal must separately name which parent may receive nodes. Do not treat `replaceChildren` as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M479-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `insertBefore`.
- Add an inert fixture that calls `insertBefore` and still starts the render path with `fileList.replaceChildren()`.
- Keep that required clear.
- State that lexical checks do not cover `prepend` unless that unit is added, and do not cover indirect paths.

M479-01 does not authorize checker or test edits, node insertion, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `insertBefore` absence; `replaceChildren` is required.
- **INFERRED:** no insertBefore-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, DOM, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M479-01 remains owner-gated.

**Unit 479 result:** a distinct `insertBefore` boundary is documented. Do not implement M479-01 without owner approval.
