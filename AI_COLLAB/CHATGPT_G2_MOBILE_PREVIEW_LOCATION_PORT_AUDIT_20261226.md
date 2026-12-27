# Unit 796 — location.port boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `location.port`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize location.port access.

`location.port` returns the port of the current URL. It is distinct from U795 `location.hostname`. The preview does not read the port.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`location.port` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `port` pattern for the location property.
2. The test module has no location.port fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `port` use.
4. `SECURITY.md` does not define a location.port policy.

**VERIFIED:** no `location.port` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `location.port` read is not covered by U795 or by existing bans. No claim covers `location.pathname` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `location.port`. Script can read the port number, which can contribute to origin observations. This preview does not read the port. Reading the port is not permission to adapt behavior based on the origin or to inspect the full URL.

`location.port` stays outside Slice 1. A future proposal must separately name `location.pathname`. Do not treat U795 or ordinary location access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M796-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `port`.
- Add an inert fixture that reads `location.port` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `hostname` or `pathname` unless those names are added, and do not cover indirect paths.

M796-01 does not authorize checker or test edits, location.port access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `port` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no location.port-specific direct guard. `location.pathname` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, location.port, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M796-01 remains owner-gated.

**Unit 796 result:** a distinct `location.port` boundary is documented. Do not implement M796-01 without owner approval.
