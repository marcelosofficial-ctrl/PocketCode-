# Unit 1009 — window.matchMedia boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not query media queries from script. `window.matchMedia` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize media-query queries.

`window.matchMedia` lets script test media features at runtime. That can alter behavior after static checks have passed. It is distinct from the static `@media` rules the checker requires.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `matchMedia` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `matchMedia` pattern. The checker requires specific static media-query strings. Those checks read the file text. They do not watch script queries made later.
2. The test module has no matchMedia fixture. Not a test run.
3. The preview script does not call `window.matchMedia`.
4. `SECURITY.md` does not define a media-query-query policy.

**VERIFIED:** no `matchMedia` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.matchMedia(...)` call in inline script is not covered by a media-query-query prohibition. The static layout checks can still fail if the required media-query strings are removed. No claim covers the static CSS.

## Boundary and threat considerations

The relevant surface is `window.matchMedia(query)`. A script can branch on viewport size or other features. The preview's safety argument depends on the static media queries remaining in force without script overrides.

Media-query queries stay outside Slice 1. A future proposal must separately name which queries are allowed and how the required static rules remain in force. Do not treat the static `@media` checks as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1009-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `matchMedia`.
- Add an inert fixture that calls `matchMedia` without acting on the result.
- Keep a positive control that the existing static media queries remain allowed.
- State that lexical checks do not cover the static CSS.

M1009-01 does not authorize checker or test edits, media-query queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `matchMedia` absence.
- **INFERRED:** no media-query-query-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, media, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1009-01 remains owner-gated.

**Unit 1009 result:** a distinct `window.matchMedia` boundary is documented. Do not implement M1009-01 without owner approval.
