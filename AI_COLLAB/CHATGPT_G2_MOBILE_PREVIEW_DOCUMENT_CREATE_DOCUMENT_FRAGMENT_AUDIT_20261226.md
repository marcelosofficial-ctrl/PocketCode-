# Unit 834 — document.createDocumentFragment boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.createDocumentFragment`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize document.createDocumentFragment access.

`document.createDocumentFragment` creates a new empty DocumentFragment. It is distinct from U833 `document.importNode`. The preview does not call document.createDocumentFragment.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.createDocumentFragment` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `createDocumentFragment` pattern.
2. The test module has no document.createDocumentFragment fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `createDocumentFragment` use.
4. `SECURITY.md` does not define a document.createDocumentFragment policy.

**VERIFIED:** no `document.createDocumentFragment` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.createDocumentFragment` call is not covered by U833 or by existing bans. No claim covers `queueMicrotask` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.createDocumentFragment`. Script can create document fragments, which can contribute to DOM construction. This preview does not call document.createDocumentFragment. Calling document.createDocumentFragment is not permission to construct or modify the DOM.

`document.createDocumentFragment` stays outside Slice 1. A future proposal must separately name `queueMicrotask`. Do not treat U833 or ordinary document access as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M834-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `createDocumentFragment`.
- Add an inert fixture that calls `document.createDocumentFragment` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `importNode` or `queueMicrotask` unless those names are added, and do not cover indirect paths.

M834-01 does not authorize checker or test edits, document.createDocumentFragment access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `createDocumentFragment` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no document.createDocumentFragment-specific direct guard. `queueMicrotask` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, document.createDocumentFragment, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M834-01 remains owner-gated.

**Unit 834 result:** a distinct `document.createDocumentFragment` boundary is documented. Do not implement M834-01 without owner approval.
