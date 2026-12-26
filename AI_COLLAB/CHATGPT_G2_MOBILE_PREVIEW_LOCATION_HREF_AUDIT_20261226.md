# Unit 709 — location.href boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not assign `location.href`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize navigation via the href property.

Assigning to `location.href` navigates to a URL and adds a session-history entry. U408 covered `location.assign`; U401 covered `location.replace`; U400 covered `location.reload`. This is the property-assignment form. The preview does not assign it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`location.href` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it. It does forbid `\bfetch\s*\(`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `location.href` pattern.
2. The test module has no location.href fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `location.href` assignment.
4. `SECURITY.md` does not define a location.href policy.

**VERIFIED:** no `location.href` guard, fixture, preview assignment, or SECURITY policy was found.

**INFERRED:** a future `location.href = url` assignment is not covered by U408, U401, or U400. No claim covers reading `location.href` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is assigning `location.href`. Script can leave the current preview document without calling a method. This preview does not navigate. An href assignment is not permission to leave the page or to place draft text in a URL.

`location.href` stays outside Slice 1. A future proposal must separately name reading the property. Do not treat U408, U401, or U400 as this assignment.

Upstream specification and browser support were **NOT RESEARCHED**.

## M709-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `location.href` assignment.
- Add an inert fixture that assigns `location.href` and does not call `location.assign`, `location.replace`, or `location.reload`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover reading `location.href` unless that name is added, and do not cover indirect paths.

M709-01 does not authorize checker or test edits, navigation, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `location.href` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no location.href-assignment-specific direct guard. Reading the property was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, navigation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M709-01 remains owner-gated.

**Unit 709 result:** a distinct `location.href` assignment boundary is documented. Do not implement M709-01 without owner approval.
