# Unit 831 — document.adoptNode boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.adoptNode`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize document.adoptNode access.

`document.adoptNode` moves a node from another document into the current document. It is distinct from U830 `navigator.permissions`. The preview does not call document.adoptNode.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.adoptNode` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `adoptNode` pattern.
2. The test module has no document.adoptNode fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `adoptNode` use.
4. `SECURITY.md` does not define a document.adoptNode policy.

**VERIFIED:** no `document.adoptNode` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.adoptNode` call is not covered by existing bans. No claim covers `structuredClone` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.adoptNode`. Script can move nodes between documents, which can contribute to DOM transfers. This preview does not call document.adoptNode. Calling document.adoptNode is not permission to transfer or modify DOM structure.

`document.adoptNode` stays outside Slice 1. A future proposal must separately name `structuredClone`. Do not treat ordinary document access as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M831-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `adoptNode`.
- Add an inert fixture that calls `document.adoptNode` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `structuredClone` unless that name is added, and do not cover indirect paths.

M831-01 does not authorize checker or test edits, document.adoptNode access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `adoptNode` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no document.adoptNode-specific direct guard. `structuredClone` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, document.adoptNode, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M831-01 remains owner-gated.

**Unit 831 result:** a distinct `document.adoptNode` boundary is documented. Do not implement M831-01 without owner approval.
