# Unit 777 — referrer boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.referrer`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize referrer access.

`document.referrer` returns the referring URL. The preview does not read the referrer.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.referrer` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `referrer` pattern.
2. The test module has no referrer fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `referrer` use.
4. `SECURITY.md` does not define a referrer policy.

**VERIFIED:** no `referrer` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.referrer` read is not covered by existing bans. No claim covers `location` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.referrer`. Script can read the referring URL, which can leak navigation history. This preview does not read the referrer. Reading the referrer is not permission to access navigation history or to adapt behavior based on the referring page.

`document.referrer` stays outside Slice 1. A future proposal must separately name `location`. Do not treat ordinary document access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M777-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `referrer`.
- Add an inert fixture that reads `document.referrer` and does not access `location`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `location` unless that name is added, and do not cover indirect paths.

M777-01 does not authorize checker or test edits, referrer access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `referrer` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no referrer-specific direct guard. `location` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, referrer, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M777-01 remains owner-gated.

**Unit 777 result:** a distinct `referrer` boundary is documented. Do not implement M777-01 without owner approval.
