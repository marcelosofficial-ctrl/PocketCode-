# Unit 714 — URLSearchParams boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `URLSearchParams`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize query-string parsing or construction.

`new URLSearchParams(init)` parses or builds a query string. It is distinct from the `URL` constructor and from location methods already audited. The preview does not parse or build query strings.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`URLSearchParams` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `URLSearchParams` pattern.
2. The test module has no URLSearchParams fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `URLSearchParams` use.
4. `SECURITY.md` does not define a URLSearchParams policy.

**VERIFIED:** no `URLSearchParams` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new URLSearchParams(...)` call is not covered by location units. No claim covers the `URL` constructor as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `URLSearchParams`. Script can parse a query string or build one that could later be used in a navigation or a request. This preview does not handle query strings. Parsing or building a query string is not permission to place draft text in a URL.

`URLSearchParams` stays outside Slice 1. A future proposal must separately name the `URL` constructor. Do not treat location units as this object.

Upstream specification and browser support were **NOT RESEARCHED**.

## M714-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `URLSearchParams`.
- Add an inert fixture that constructs `URLSearchParams` and does not assign `location.href` or call `fetch(`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover the `URL` constructor unless that name is added, and do not cover indirect paths.

M714-01 does not authorize checker or test edits, query-string handling, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `URLSearchParams` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no URLSearchParams-specific direct guard. The `URL` constructor was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, query, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M714-01 remains owner-gated.

**Unit 714 result:** a distinct `URLSearchParams` boundary is documented. Do not implement M714-01 without owner approval.
