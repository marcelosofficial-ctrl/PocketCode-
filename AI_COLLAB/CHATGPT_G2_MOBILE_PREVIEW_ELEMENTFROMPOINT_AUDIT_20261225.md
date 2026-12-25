# Unit 335 — document.elementFromPoint boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `d3cebb9ffdcaf8ea54aee33ddd4c86775a525a0a`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use hit-testing. `document.elementFromPoint` (or `.elementsFromPoint`) is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize hit tests.

`document.elementFromPoint` lets script find the top element at coordinates. That can probe the DOM after static checks have passed. It is distinct from ordinary event targets and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `elementFromPoint` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `elementFromPoint` or `elementsFromPoint` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch hit tests made later.
2. The test module has no elementFromPoint fixture. Not a test run.
3. The preview script does not call `elementFromPoint`.
4. `SECURITY.md` does not define a hit-testing policy.

**VERIFIED:** no `elementFromPoint` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.elementFromPoint(...)` call in inline script is not covered by a hit-testing prohibition. Existing event handlers do not cover this. No claim covers other hit-test paths.

## Boundary and threat considerations

The relevant surface is `document.elementFromPoint` / `elementsFromPoint`. A script can probe elements under coordinates. The preview's safety argument depends on no unexpected DOM probing beyond the current page session.

Hit testing stays outside Slice 1. A future proposal must separately name which hit tests may be used and how the no-telemetry boundary remains in force. Do not treat event targets as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M335-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `elementFromPoint`.
- Add an inert fixture that checks for `elementFromPoint` without calling it.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other probing APIs or indirect paths.

M335-01 does not authorize checker or test edits, hit tests, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `elementFromPoint` absence.
- **INFERRED:** no elementFromPoint-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, elementFromPoint, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M335-01 remains owner-gated.

**Unit 335 result:** a distinct `elementFromPoint` boundary is documented. Do not implement M335-01 without owner approval.
