# Unit 322 — navigator.presentation boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `06c693ffba8bc44dd64bfdc405973ebd170626a7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Presentation API. `navigator.presentation` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize presentation requests.

`navigator.presentation.defaultRequest` or `PresentationRequest` lets script request display on an external screen. That can open a second display context after static checks have passed. It is distinct from ordinary window.open and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `navigator.presentation` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `presentation` or `PresentationRequest` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch presentation requests made later.
2. The test module has no presentation fixture. Not a test run.
3. The preview script does not access `navigator.presentation`.
4. `SECURITY.md` does not define a presentation policy.

**VERIFIED:** no `navigator.presentation` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.presentation` or `new PresentationRequest(...)` call in inline script is not covered by a presentation prohibition. Existing window.open bans do not cover this. No claim covers other display paths.

## Boundary and threat considerations

The relevant surface is `navigator.presentation` and `PresentationRequest`. A script can request a presentation on another display. The preview's safety argument depends on no unexpected second-context opening beyond the current page session.

Presentation API stays outside Slice 1. A future proposal must separately name which presentations may be requested and how the no-telemetry boundary remains in force. Do not treat window.open as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M322-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `presentation` or `PresentationRequest`.
- Add an inert fixture that checks for `navigator.presentation` without requesting a display.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other display APIs or indirect paths.

M322-01 does not authorize checker or test edits, presentations, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.presentation` absence.
- **INFERRED:** no presentation-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, presentation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M322-01 remains owner-gated.

**Unit 322 result:** a distinct `navigator.presentation` boundary is documented. Do not implement M322-01 without owner approval.
