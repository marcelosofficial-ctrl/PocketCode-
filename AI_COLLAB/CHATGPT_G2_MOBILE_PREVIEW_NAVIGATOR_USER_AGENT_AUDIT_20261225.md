# Unit 513 — navigator.userAgent boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `navigator.userAgent`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a user-agent read.

`navigator.userAgent` is the browser's identity string. U483 covered `navigator.webdriver`. U488 covered `hardwareConcurrency`. This property is the user-agent string. `navigator.platform` was absent in an earlier scan of these pins and is not this property.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.userAgent` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `userAgent` pattern.
2. The test module has no userAgent fixture. Not a test run.
3. The preview does not read `navigator.userAgent` and does not branch on a browser name.
4. `SECURITY.md` does not define a user-agent policy.

**VERIFIED:** no `userAgent` guard, fixture, preview read, or SECURITY policy was found.

**INFERRED:** a future `navigator.userAgent` read is not covered by U483 or U488. No claim covers `navigator.platform` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.userAgent`. The string names the browser and often the OS. Script can behave differently for one browser, or send the string out. This preview should behave the same way on every phone. A user-agent read is not permission to fingerprint the browser or to change the boundary based on it.

`navigator.userAgent` stays outside Slice 1. A future proposal must separately name `platform` and other navigator identity fields. Do not treat U483 as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M513-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `userAgent`.
- Add an inert fixture that reads `navigator.userAgent` and does not read `navigator.webdriver` or `hardwareConcurrency`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `navigator.platform` unless that name is added, and do not cover indirect paths.

M513-01 does not authorize checker or test edits, user-agent reads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `userAgent` absence.
- **INFERRED:** no userAgent-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, identity, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M513-01 remains owner-gated.

**Unit 513 result:** a distinct `navigator.userAgent` boundary is documented. Do not implement M513-01 without owner approval.
