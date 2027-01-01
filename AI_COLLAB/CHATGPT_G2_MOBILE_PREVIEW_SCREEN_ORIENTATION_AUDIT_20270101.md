# Unit 1010 — screen.orientation boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Screen Orientation API. `screen.orientation` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize orientation access.

`screen.orientation` lets script read or lock the screen orientation. That can change presentation after static checks have passed. It is distinct from static media queries and from matchMedia.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `screen.orientation` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `orientation` pattern. The checker requires specific static media queries. Those checks read the file text. They do not watch orientation access made later.
2. The test module has no orientation fixture. Not a test run.
3. The preview script does not access `screen.orientation`.
4. `SECURITY.md` does not define an orientation policy.

**VERIFIED:** no `screen.orientation` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `screen.orientation.lock(...)` call in inline script is not covered by an orientation prohibition. The static layout checks can still fail if required media-query strings are removed. No claim covers matchMedia.

## Boundary and threat considerations

The relevant surface is `screen.orientation.lock` and `.type`. A script can force landscape or portrait. The preview's safety argument depends on the page remaining responsive without forced orientation.

Screen orientation stays outside Slice 1. A future proposal must separately name which orientations are allowed and how the responsive layout remains in force. Do not treat the static media queries as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1010-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `orientation`.
- Add an inert fixture that reads `screen.orientation.type` without locking.
- Keep a positive control that the existing static media queries remain allowed.
- State that lexical checks do not cover matchMedia.

M1010-01 does not authorize checker or test edits, orientation, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `screen.orientation` absence.
- **INFERRED:** no orientation-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, orientation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1010-01 remains owner-gated.

**Unit 1010 result:** a distinct `screen.orientation` boundary is documented. Do not implement M1010-01 without owner approval.
