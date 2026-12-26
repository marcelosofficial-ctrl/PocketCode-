# Unit 761 — matchMedia boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `window.matchMedia`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize media-query matching.

`window.matchMedia(query)` returns a MediaQueryList that can be used to test media queries. It is distinct from U760 `devicePixelRatio`. The preview does not match media queries.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.matchMedia` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `matchMedia` pattern.
2. The test module has no matchMedia fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `matchMedia` use.
4. `SECURITY.md` does not define a matchMedia policy.

**VERIFIED:** no `matchMedia` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.matchMedia(...)` call is not covered by U760 or by existing bans. No claim covers CSS media queries as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.matchMedia`. Script can test media queries and listen for changes, which can contribute to fingerprinting. This preview does not match media queries. Matching media queries is not permission to adapt behavior or to fingerprint the device.

`window.matchMedia` stays outside Slice 1. A future proposal must keep it separate from `devicePixelRatio`. Do not treat U760 or ordinary window access as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M761-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `matchMedia`.
- Add an inert fixture that calls `window.matchMedia` and does not add a listener.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover CSS media queries or `devicePixelRatio` unless those names are added, and do not cover indirect paths.

M761-01 does not authorize checker or test edits, media-query matching, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `matchMedia` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no matchMedia-specific direct guard. CSS media queries were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, media query, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M761-01 remains owner-gated.

**Unit 761 result:** a distinct `matchMedia` boundary is documented. Do not implement M761-01 without owner approval.
