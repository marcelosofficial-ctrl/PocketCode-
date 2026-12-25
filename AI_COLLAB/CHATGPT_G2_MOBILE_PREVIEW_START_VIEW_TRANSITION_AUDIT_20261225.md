# Unit 287 — startViewTransition boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the View Transitions API. `startViewTransition` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize view transitions.

`document.startViewTransition` lets script capture the current state, run a callback that mutates the DOM, and animate the difference. That can hide or replace controls during the transition after static checks have passed. It is distinct from ordinary CSS transitions in the static style block.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `startViewTransition` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `startViewTransition` pattern. The checker requires specific static layout rules. Those checks read the file text. They do not watch transitions started later.
2. The test module has no view-transition fixture. Not a test run.
3. The preview has no call to `startViewTransition`. Its CSS has no `view-transition-name` rules.
4. `SECURITY.md` does not define a view-transition policy.

**VERIFIED:** no `startViewTransition` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.startViewTransition(...)` call in inline script is not covered by a view-transition prohibition. The static layout checks can still fail if the required CSS strings are removed from the file. No claim covers ordinary CSS transitions or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.startViewTransition(callback)`. A script can use the callback to set `display: none` on the boundary text or the disabled Run explanation while the transition runs. The preview's safety argument depends on that text staying visible without animation-driven removal.

View transitions stay outside Slice 1. A future proposal must separately name which transitions are allowed and how the required layout strings remain in force. Do not treat the static CSS as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M287-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `startViewTransition`.
- Add an inert fixture that calls `document.startViewTransition` without removing the required static CSS.
- Keep a positive control that the existing static style block remains allowed.
- State that lexical checks do not cover ordinary CSS transitions, and do not cover indirect paths.

M287-01 does not authorize checker or test edits, view transitions, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `startViewTransition` absence.
- **INFERRED:** no view-transition-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, transition, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M287-01 remains owner-gated.

**Unit 287 result:** a distinct `startViewTransition` boundary is documented. Do not implement M287-01 without owner approval.
