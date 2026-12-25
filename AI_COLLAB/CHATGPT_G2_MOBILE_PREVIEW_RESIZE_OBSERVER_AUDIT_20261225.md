# Unit 296 — ResizeObserver boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not observe element resizes. `ResizeObserver` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize resize observation.

`new ResizeObserver` lets script receive callbacks when an element changes size. That can trigger DOM or style changes after static checks have passed. It is distinct from ordinary window resize listeners and from the static media queries.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `ResizeObserver` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `ResizeObserver` pattern. The checker requires specific static media-query strings. Those checks read the file text. They do not watch observers created later.
2. The test module has no ResizeObserver fixture. Not a test run.
3. The preview script does not create a `ResizeObserver`.
4. `SECURITY.md` does not define a resize-observer policy.

**VERIFIED:** no `ResizeObserver` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new ResizeObserver(...)` call in inline script is not covered by an observer prohibition. The static layout checks can still fail if the required media-query strings are removed from the file. No claim covers window resize listeners or indirect paths.

## Boundary and threat considerations

The relevant surface is `new ResizeObserver(callback)`. A script can use the callback to alter layout or hide boundary text when the viewport changes. The preview's safety argument depends on the static media queries and boundary text remaining in force without observation-driven overrides.

Resize observation stays outside Slice 1. A future proposal must separately name which observations are allowed and how the required layout strings remain in force. Do not treat the static media queries as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M296-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `ResizeObserver`.
- Add an inert fixture that creates an observer without attaching it to required elements.
- Keep a positive control that the existing static media queries remain allowed.
- State that lexical checks do not cover window resize listeners or indirect paths.

M296-01 does not authorize checker or test edits, resize observation, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `ResizeObserver` absence.
- **INFERRED:** no resize-observer-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, observer, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M296-01 remains owner-gated.

**Unit 296 result:** a distinct `ResizeObserver` boundary is documented. Do not implement M296-01 without owner approval.
