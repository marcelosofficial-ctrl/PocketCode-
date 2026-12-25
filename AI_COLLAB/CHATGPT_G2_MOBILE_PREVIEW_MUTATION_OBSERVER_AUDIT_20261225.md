# Unit 297 — MutationObserver boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not observe DOM mutations. `MutationObserver` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize mutation observation.

`new MutationObserver` lets script receive callbacks when the DOM changes. That can react to or further alter the page after static checks have passed. It is distinct from ordinary event listeners and from the static HTML structure.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `MutationObserver` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `MutationObserver` pattern. The checker requires specific static HTML structure and IDs. Those checks read the file text. They do not watch observers created later.
2. The test module has no MutationObserver fixture. Not a test run.
3. The preview script does not create a `MutationObserver`.
4. `SECURITY.md` does not define a mutation-observer policy.

**VERIFIED:** no `MutationObserver` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new MutationObserver(...)` call in inline script is not covered by an observer prohibition. The static structure checks can still fail if the required IDs or text are removed from the file. No claim covers other observers or indirect paths.

## Boundary and threat considerations

The relevant surface is `new MutationObserver(callback)`. A script can use the callback to reverse or further change the disabled state of Run or the boundary text when the DOM mutates. The preview's safety argument depends on those elements remaining as written without observation-driven overrides.

Mutation observation stays outside Slice 1. A future proposal must separately name which observations are allowed and how the required structure remains in force. Do not treat the static HTML checks as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M297-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `MutationObserver`.
- Add an inert fixture that creates an observer without observing required elements.
- Keep a positive control that the existing static structure remains allowed.
- State that lexical checks do not cover other observers or indirect paths.

M297-01 does not authorize checker or test edits, mutation observation, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `MutationObserver` absence.
- **INFERRED:** no mutation-observer-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, observer, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M297-01 remains owner-gated.

**Unit 297 result:** a distinct `MutationObserver` boundary is documented. Do not implement M297-01 without owner approval.
