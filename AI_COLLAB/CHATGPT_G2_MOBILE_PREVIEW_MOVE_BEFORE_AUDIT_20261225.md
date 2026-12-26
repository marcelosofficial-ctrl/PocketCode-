# Unit 457 — moveBefore boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `moveBefore`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize moving a live node.

`element.moveBefore(node, child)` moves an existing node to a new parent without cloning it and without resetting its state. It is distinct from U456 `importNode`, which copies, and from `replaceChildren`, which the preview uses to clear the file list. The checker requires that `replaceChildren` call. It does not name `moveBefore`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | render-path checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`moveBefore` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. The checker has no `moveBefore` pattern. It requires `fileList.replaceChildren()` at the start of the render path.
2. The test module has no `moveBefore` fixture. Not a test run.
3. The preview does not move an existing node with `moveBefore`.
4. `SECURITY.md` does not define a moveBefore policy.

**VERIFIED:** no `moveBefore` guard, fixture, preview call, or SECURITY policy was found. `replaceChildren` is present and required.

**INFERRED:** a future `moveBefore` call is not covered by the `replaceChildren` requirement. No claim covers `insertBefore`, which was not this method, or indirect paths.

## Boundary and threat considerations

The relevant surface is `moveBefore`. It can move a live control, including the textarea or a boundary statement, to another parent while keeping listeners and form state. That can rearrange the page without parsing HTML. This preview clears and rebuilds the file list. It does not rearrange the boundary text. Moving a live node is not permission to relocate the page's controls.

`moveBefore` stays outside Slice 1. A future proposal must separately name which node may move. Do not treat `replaceChildren` as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M457-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `moveBefore`.
- Add an inert fixture that calls `moveBefore` and still starts the render path with `fileList.replaceChildren()`.
- Keep that required clear.
- State that lexical checks do not cover `insertBefore` unless that unit is added, and do not cover indirect paths.

M457-01 does not authorize checker or test edits, node moves, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `moveBefore` absence; `replaceChildren` is required.
- **INFERRED:** no moveBefore-specific direct guard. `insertBefore` was not this unit.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, DOM, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M457-01 remains owner-gated.

**Unit 457 result:** a distinct `moveBefore` boundary is documented. Do not implement M457-01 without owner approval.
