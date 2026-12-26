# Unit 370 — document.documentElement boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `9ad4e583927fce0df0b52ef8274a3f09bd470fa3`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the document element. `document.documentElement` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize documentElement access.

`document.documentElement` lets script access the root element. That can enable DOM manipulation after static checks have passed. It is distinct from ordinary element queries and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `documentElement` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `documentElement` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch documentElement access made later.
2. The test module has no documentElement fixture. Not a test run.
3. The preview script does not access `document.documentElement`.
4. `SECURITY.md` does not define a documentElement policy.

**VERIFIED:** no `document.documentElement` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.documentElement` access in inline script is not covered by a documentElement prohibition. Existing element queries do not cover this. No claim covers other DOM paths.

## Boundary and threat considerations

The relevant surface is `document.documentElement`. A script can access the root element. The preview's safety argument depends on no unexpected root access beyond the current page session.

Document element stays outside Slice 1. A future proposal must separately name which documentElement operations may be used and how the no-telemetry boundary remains in force. Do not treat ordinary queries as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M370-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `documentElement`.
- Add an inert fixture that checks for `document.documentElement` without accessing.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other DOM APIs or indirect paths.

M370-01 does not authorize checker or test edits, documentElement access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `documentElement` absence.
- **INFERRED:** no documentElement-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, documentElement, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M370-01 remains owner-gated.

**Unit 370 result:** a distinct `document.documentElement` boundary is documented. Do not implement M370-01 without owner approval.
