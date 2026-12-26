# Unit 718 — URL constructor boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the `URL` constructor. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize URL construction.

`new URL(url, base)` parses a URL. It is distinct from U714 `URLSearchParams` and from the location units already audited. The preview does not construct a URL object.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

The `URL` constructor was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `URL` constructor pattern.
2. The test module has no URL constructor fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `URL` constructor use.
4. `SECURITY.md` does not define a URL constructor policy.

**VERIFIED:** no `URL` constructor guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new URL(...)` call is not covered by U714 or by the location units. No claim covers `URL.createObjectURL` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is the `URL` constructor. Script can parse a URL that could later be used in a navigation or a request. This preview does not construct URL objects. Constructing a URL is not permission to place draft text in a URL or to navigate.

The `URL` constructor stays outside Slice 1. A future proposal must separately name `URL.createObjectURL`. Do not treat U714 or the location units as this constructor.

Upstream specification and browser support were **NOT RESEARCHED**.

## M718-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for the `URL` constructor.
- Add an inert fixture that constructs a `URL` and does not assign `location.href` or call `fetch(`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `URL.createObjectURL` unless that name is added, and do not cover indirect paths.

M718-01 does not authorize checker or test edits, URL construction, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `URL` constructor absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no URL-constructor-specific direct guard. `URL.createObjectURL` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, URL, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M718-01 remains owner-gated.

**Unit 718 result:** a distinct `URL` constructor boundary is documented. Do not implement M718-01 without owner approval.
