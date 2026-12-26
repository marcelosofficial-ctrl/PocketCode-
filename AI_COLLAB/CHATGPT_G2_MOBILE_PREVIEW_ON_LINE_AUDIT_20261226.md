# Unit 759 — onLine boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.onLine`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize online-status access.

`navigator.onLine` returns a boolean indicating whether the browser is online. The preview does not read the online status.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.onLine` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `onLine` pattern.
2. The test module has no onLine fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `onLine` use.
4. `SECURITY.md` does not define an onLine policy.

**VERIFIED:** no `onLine` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.onLine` read is not covered by existing bans. No claim covers the `online` or `offline` events as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.onLine`. Script can detect whether the browser reports being online. This preview does not read the online status. Reading the online status is not permission to adapt behavior based on connectivity or to infer network conditions.

`navigator.onLine` stays outside Slice 1. A future proposal must separately name the `online` and `offline` events. Do not treat ordinary navigator access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M759-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `onLine`.
- Add an inert fixture that reads `navigator.onLine` and does not listen for `online` or `offline`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover the `online` or `offline` events unless those names are added, and do not cover indirect paths.

M759-01 does not authorize checker or test edits, online-status access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `onLine` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no onLine-specific direct guard. The `online` and `offline` events were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, online, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M759-01 remains owner-gated.

**Unit 759 result:** a distinct `onLine` boundary is documented. Do not implement M759-01 without owner approval.
