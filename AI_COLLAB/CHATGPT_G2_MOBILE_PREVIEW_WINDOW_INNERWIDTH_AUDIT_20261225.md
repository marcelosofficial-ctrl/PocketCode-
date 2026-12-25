# Unit 339 — window.innerWidth boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `fbb5072642400936e4a25a3a213c27381f4e5942`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use viewport size queries. `window.innerWidth` (or `.innerHeight`, `.outerWidth`) is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize viewport-size reads.

`window.innerWidth` lets script read the viewport width. That can expose layout characteristics after static checks have passed. It is distinct from ordinary CSS media queries and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `innerWidth` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `innerWidth` or `innerHeight` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch viewport queries made later.
2. The test module has no innerWidth fixture. Not a test run.
3. The preview script does not access `window.innerWidth` or related properties.
4. `SECURITY.md` does not define a viewport-size policy.

**VERIFIED:** no `window.innerWidth` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.innerWidth` or `.innerHeight` read in inline script is not covered by a viewport-size prohibition. Existing CSS media queries do not cover this. No claim covers other layout paths.

## Boundary and threat considerations

The relevant surface is `window.innerWidth` / `innerHeight` / `outerWidth` / `outerHeight`. A script can read viewport metrics. The preview's safety argument depends on no unexpected layout queries beyond the current page session.

Viewport size stays outside Slice 1. A future proposal must separately name which viewport reads may be used and how the no-telemetry boundary remains in force. Do not treat CSS as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M339-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `innerWidth` or `innerHeight`.
- Add an inert fixture that checks for `window.innerWidth` without reading.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other layout APIs or indirect paths.

M339-01 does not authorize checker or test edits, viewport queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `innerWidth` absence.
- **INFERRED:** no innerWidth-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, innerWidth, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M339-01 remains owner-gated.

**Unit 339 result:** a distinct `window.innerWidth` boundary is documented. Do not implement M339-01 without owner approval.
