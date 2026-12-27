# Unit 869 — scrollIntoView boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `scrollIntoView`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize scrollIntoView access.

`scrollIntoView` scrolls an element into the visible area. It is distinct from other scroll APIs. The preview does not access scrollIntoView.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`scrollIntoView` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `scrollIntoView` pattern.
2. The test module has no scrollIntoView fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `scrollIntoView` use.
4. `SECURITY.md` does not define a scrollIntoView policy.

**VERIFIED:** no `scrollIntoView` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `scrollIntoView` access is not covered by existing bans. No claim covers other scroll properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `scrollIntoView`. Script can scroll elements into view. This preview does not access scrollIntoView. Accessing scrollIntoView is not permission to scroll or manipulate viewport.

`scrollIntoView` stays outside Slice 1. A future proposal must separately name related scroll properties. Do not treat other scroll access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M869-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `scrollIntoView`.
- Add an inert fixture that calls `scrollIntoView` and does not use the result for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other scroll APIs or related properties unless those names are added, and do not cover indirect paths.

M869-01 does not authorize checker or test edits, scrollIntoView access, scrolling, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `scrollIntoView` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no scrollIntoView-specific direct guard. Related scroll properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, scrollIntoView, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M869-01 remains owner-gated.

**Unit 869 result:** a distinct `scrollIntoView` boundary is documented. Do not implement M869-01 without owner approval.
