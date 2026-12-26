# Unit 775 — appName boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.appName`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize app-name access.

`navigator.appName` returns the application name. It is distinct from U774 `navigator.vendor`. The preview does not read the app name.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.appName` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `appName` pattern.
2. The test module has no appName fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `appName` use.
4. `SECURITY.md` does not define an appName policy.

**VERIFIED:** no `appName` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.appName` read is not covered by U774 or by existing bans. No claim covers `appVersion` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.appName`. Script can read the application name, which can contribute to fingerprinting. This preview does not read the app name. Reading the app name is not permission to adapt behavior or to fingerprint the browser.

`navigator.appName` stays outside Slice 1. A future proposal must separately name `appVersion`. Do not treat U774 or ordinary navigator access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M775-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `appName`.
- Add an inert fixture that reads `navigator.appName` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `vendor` or `appVersion` unless those names are added, and do not cover indirect paths.

M775-01 does not authorize checker or test edits, app-name access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `appName` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no appName-specific direct guard. `appVersion` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, app name, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M775-01 remains owner-gated.

**Unit 775 result:** a distinct `appName` boundary is documented. Do not implement M775-01 without owner approval.
