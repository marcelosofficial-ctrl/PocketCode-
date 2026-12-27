# Unit 799 — location.hash boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `location.hash`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize location.hash access.

`location.hash` returns the fragment identifier of the current URL. It is distinct from U798 `location.search`. The preview does not read the hash.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`location.hash` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `hash` pattern for the location property.
2. The test module has no location.hash fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `hash` use.
4. `SECURITY.md` does not define a location.hash policy.

**VERIFIED:** no `location.hash` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `location.hash` read is not covered by U798 or by existing bans. No claim covers `location.origin` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `location.hash`. Script can read the fragment, which can contribute to navigation observations. This preview does not read the hash. Reading the hash is not permission to adapt behavior based on the fragment or to inspect the full URL.

`location.hash` stays outside Slice 1. A future proposal must separately name `location.origin`. Do not treat U798 or ordinary location access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M799-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `hash`.
- Add an inert fixture that reads `location.hash` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `search` or `origin` unless those names are added, and do not cover indirect paths.

M799-01 does not authorize checker or test edits, location.hash access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `hash` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no location.hash-specific direct guard. `location.origin` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, location.hash, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M799-01 remains owner-gated.

**Unit 799 result:** a distinct `location.hash` boundary is documented. Do not implement M799-01 without owner approval.
