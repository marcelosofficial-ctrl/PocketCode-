# Unit 882 — matches boundary audit

Date: 2026-12-27  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `matches`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize matches access.

`matches` tests whether an element matches a CSS selector. It is distinct from U868 `querySelector`. The preview does not access matches.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`matches` was re-checked against these unchanged pins on 2026-12-27. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `matches` pattern.
2. The test module has no matches fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `matches` use.
4. `SECURITY.md` does not define a matches policy.

**VERIFIED:** no `matches` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `matches` access is not covered by other query units or by existing bans. No claim covers other matching properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `matches`. Script can test element matching. This preview does not access matches. Accessing matches is not permission to query or test the DOM.

`matches` stays outside Slice 1. A future proposal must separately name related matching properties. Do not treat querySelector access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M882-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `matches`.
- Add an inert fixture that calls `matches` and does not use the result for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other matching APIs or related properties unless those names are added, and do not cover indirect paths.

M882-01 does not authorize checker or test edits, matches access, DOM matching, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `matches` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no matches-specific direct guard. Related matching properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, matches, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M882-01 remains owner-gated.

**Unit 882 result:** a distinct `matches` boundary is documented. Do not implement M882-01 without owner approval.
