# Unit 797 — location.pathname boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `location.pathname`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize location.pathname access.

`location.pathname` returns the path of the current URL. It is distinct from U796 `location.port` and U709 `location.href`. The preview does not read the pathname.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`location.pathname` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `pathname` pattern.
2. The test module has no location.pathname fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `pathname` use.
4. `SECURITY.md` does not define a location.pathname policy.

**VERIFIED:** no `location.pathname` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `location.pathname` read is not covered by U796 or by existing bans. No claim covers other location properties as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `location.pathname`. Script can read the URL path, which can contribute to navigation observations. This preview does not read the pathname. Reading the pathname is not permission to adapt behavior based on the path or to inspect the full URL.

`location.pathname` stays outside Slice 1. A future proposal must separately name related location properties. Do not treat U796 or ordinary location access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M797-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `pathname`.
- Add an inert fixture that reads `location.pathname` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `port` or `href` unless those names are added, and do not cover indirect paths.

M797-01 does not authorize checker or test edits, location.pathname access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `pathname` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no location.pathname-specific direct guard. Other location properties were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, location.pathname, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M797-01 remains owner-gated.

**Unit 797 result:** a distinct `location.pathname` boundary is documented. Do not implement M797-01 without owner approval.
