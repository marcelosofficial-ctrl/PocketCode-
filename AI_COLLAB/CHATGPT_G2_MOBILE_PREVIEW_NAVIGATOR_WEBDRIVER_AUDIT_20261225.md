# Unit 483 — navigator.webdriver boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `navigator.webdriver`. `navigator.webdriver` and `webdriver` are absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize an automation check.

`navigator.webdriver` is true when the browser says it is being controlled by automation. Script sometimes uses that bit to change behavior. The preview does not branch on it. `navigator.userAgent` was absent in the same scan and is not this property.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.webdriver` and `webdriver` were re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `webdriver` pattern.
2. The test module has no webdriver fixture. Not a test run.
3. The preview does not read `navigator.webdriver`.
4. `SECURITY.md` does not define an automation-detection policy.

**VERIFIED:** no `webdriver` guard, fixture, preview read, or SECURITY policy was found.

**INFERRED:** a future `navigator.webdriver` read is not covered by a user-agent ban that does not exist in these bytes. No claim covers `navigator.userAgent` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.webdriver`. Reading it does not grant a device. It tells the page whether automation is declared. A page can then hide, break, or behave differently under test. This preview should behave the same way in a normal browser and in a review browser. An automation bit is not permission to change the boundary based on who opened the page.

`navigator.webdriver` stays outside Slice 1. A future proposal must separately name any other fingerprint, including `userAgent`. Do not treat a layout check as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M483-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `webdriver`.
- Add an inert fixture that reads `navigator.webdriver` and does not read `navigator.userAgent`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `userAgent` unless that unit is added, and do not cover indirect paths.

M483-01 does not authorize checker or test edits, automation detection, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `webdriver` absence.
- **INFERRED:** no webdriver-specific direct guard. `userAgent` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, automation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M483-01 remains owner-gated.

**Unit 483 result:** a distinct `navigator.webdriver` boundary is documented. Do not implement M483-01 without owner approval.
