# Unit 480 — adoptNode boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `adoptNode`. `document.adoptNode` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize adopting a node from another document.

`document.adoptNode(node)` moves a node into this document. It does not copy it. U456 `importNode` copies. U465 `contentWindow` is how a script might reach the other document. The preview builds rows in this document only.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.adoptNode` was re-scanned across those bytes on 2026-12-25. A follow-up of these same bytes found no `<iframe` in the preview.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `adoptNode` pattern.
2. The test module has no adoptNode fixture. Not a test run.
3. The preview does not adopt a node.
4. `SECURITY.md` does not define an adoptNode policy.

**VERIFIED:** no `adoptNode` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `document.adoptNode(node)` call is not covered by U456. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `adoptNode`. A node from a parsed document or a frame can be moved into the live page, keeping its identity. Listeners on it come with it. This preview has no second document. Adopting a node is not permission to pull outside markup into the page.

`adoptNode` stays outside Slice 1. A future proposal must separately name the source document. Do not treat U456 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M480-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `adoptNode`.
- Add an inert fixture that calls `adoptNode` and does not call `importNode`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M480-01 does not authorize checker or test edits, node adoption, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `adoptNode` absence; no `<iframe` in the preview bytes.
- **INFERRED:** no adoptNode-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, DOM, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M480-01 remains owner-gated.

**Unit 480 result:** a distinct `adoptNode` boundary is documented. Do not implement M480-01 without owner approval.
