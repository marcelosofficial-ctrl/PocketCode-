# Unit 812 — document.documentElement boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.documentElement`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize document.documentElement access.

`document.documentElement` returns the root element of the document. It is distinct from U811 `document.baseURI`. The preview does not access the document element.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.documentElement` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `documentElement` pattern.
2. The test module has no document.documentElement fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `documentElement` use.
4. `SECURITY.md` does not define a document.documentElement policy.

**VERIFIED:** no `document.documentElement` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.documentElement` access is not covered by U811 or by existing bans. No claim covers other document tree properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.documentElement`. Script can access the root element, which can contribute to DOM observations or mutations. This preview does not access the document element. Accessing the document element is not permission to traverse or modify the DOM.

`document.documentElement` stays outside Slice 1. A future proposal must separately name related document tree properties. Do not treat U811 or ordinary document access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M812-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `documentElement`.
- Add an inert fixture that reads `document.documentElement` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `baseURI` unless that name is added, and do not cover indirect paths.

M812-01 does not authorize checker or test edits, document.documentElement access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `documentElement` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no document.documentElement-specific direct guard. Related document tree properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, document.documentElement, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M812-01 remains owner-gated.

**Unit 812 result:** a distinct `document.documentElement` boundary is documented. Do not implement M812-01 without owner approval.
