# Unit 779 — appCodeName boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.appCodeName`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize appCodeName access.

`navigator.appCodeName` returns the application code name string. It is distinct from U778 `navigator.product` and U775 `navigator.appName`. The preview does not read the appCodeName.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.appCodeName` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `appCodeName` pattern.
2. The test module has no appCodeName fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `appCodeName` use.
4. `SECURITY.md` does not define an appCodeName policy.

**VERIFIED:** no `navigator.appCodeName` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.appCodeName` read is not covered by U778 or by existing bans. No claim covers `product` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.appCodeName`. Script can read the code name string, which can contribute to fingerprinting. This preview does not read the appCodeName. Reading the appCodeName is not permission to adapt behavior or to fingerprint the browser.

`navigator.appCodeName` stays outside Slice 1. A future proposal must separately name `product`. Do not treat U778 or ordinary navigator access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M779-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `appCodeName`.
- Add an inert fixture that reads `navigator.appCodeName` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `product` or `appName` unless those names are added, and do not cover indirect paths.

M779-01 does not authorize checker or test edits, appCodeName access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `appCodeName` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no appCodeName-specific direct guard. `product` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, appCodeName, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M779-01 remains owner-gated.

**Unit 779 result:** a distinct `appCodeName` boundary is documented. Do not implement M779-01 without owner approval.
