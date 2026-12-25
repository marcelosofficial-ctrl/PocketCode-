# Unit 342 — window.scrollX boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `789abf66118717ae51ea8071d841df42bca0221a`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use scroll position. `window.scrollX` (or `.scrollY`, `.pageXOffset`) is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize scroll-position reads.

`window.scrollX` lets script read the horizontal scroll offset. That can expose layout state after static checks have passed. It is distinct from ordinary scroll events and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `scrollX` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `scrollX` or `scrollY` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch scroll queries made later.
2. The test module has no scrollX fixture. Not a test run.
3. The preview script does not access `window.scrollX` or related properties.
4. `SECURITY.md` does not define a scroll-position policy.

**VERIFIED:** no `window.scrollX` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.scrollX` or `.scrollY` read in inline script is not covered by a scroll-position prohibition. Existing scroll events do not cover this. No claim covers other scroll paths.

## Boundary and threat considerations

The relevant surface is `window.scrollX` / `scrollY` / `pageXOffset` / `pageYOffset`. A script can read scroll offsets. The preview's safety argument depends on no unexpected scroll-state queries beyond the current page session.

Scroll position stays outside Slice 1. A future proposal must separately name which scroll reads may be used and how the no-telemetry boundary remains in force. Do not treat scroll events as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M342-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `scrollX` or `scrollY`.
- Add an inert fixture that checks for `window.scrollX` without reading.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other scroll APIs or indirect paths.

M342-01 does not authorize checker or test edits, scroll queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `scrollX` absence.
- **INFERRED:** no scrollX-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, scrollX, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M342-01 remains owner-gated.

**Unit 342 result:** a distinct `window.scrollX` boundary is documented. Do not implement M342-01 without owner approval.
