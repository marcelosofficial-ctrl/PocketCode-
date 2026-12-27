# Unit 839 — document.createTextNode boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.createTextNode`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize document.createTextNode access.

`document.createTextNode` creates a new text node. It is distinct from U838 `document.createElementNS`. The preview does not call document.createTextNode.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.createTextNode` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `createTextNode` pattern.
2. The test module has no document.createTextNode fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `createTextNode` use.
4. `SECURITY.md` does not define a document.createTextNode policy.

**VERIFIED:** no `document.createTextNode` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.createTextNode` call is not covered by U838 or by existing bans. No claim covers `document.createComment` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.createTextNode`. Script can create text nodes, which can contribute to DOM construction. This preview does not call document.createTextNode. Calling document.createTextNode is not permission to construct or modify the DOM.

`document.createTextNode` stays outside Slice 1. A future proposal must separately name `document.createComment`. Do not treat U838 or ordinary document access as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M839-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `createTextNode`.
- Add an inert fixture that calls `document.createTextNode` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `createElementNS` or `createComment` unless those names are added, and do not cover indirect paths.

M839-01 does not authorize checker or test edits, document.createTextNode access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `createTextNode` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no document.createTextNode-specific direct guard. `document.createComment` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, document.createTextNode, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M839-01 remains owner-gated.

**Unit 839 result:** a distinct `document.createTextNode` boundary is documented. Do not implement M839-01 without owner approval.
