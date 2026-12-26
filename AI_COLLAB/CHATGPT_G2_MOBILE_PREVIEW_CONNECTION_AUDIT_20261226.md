# Unit 742 — connection boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.connection`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize network-information access.

`navigator.connection` provides network type, effective type, and downlink estimates. The preview does not access network information.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.connection` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `connection` pattern.
2. The test module has no connection fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `connection` use.
4. `SECURITY.md` does not define a connection policy.

**VERIFIED:** no `connection` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.connection` read is not covered by existing bans. No claim covers other network APIs as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.connection`. Script can read network type and estimated bandwidth. This preview does not access network information. Accessing network information is not permission to fingerprint the connection or to adapt behavior based on network conditions.

`navigator.connection` stays outside Slice 1. A future proposal must separately name other network APIs. Do not treat ordinary navigator access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M742-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `connection`.
- Add an inert fixture that reads `navigator.connection` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other network APIs unless those names are added, and do not cover indirect paths.

M742-01 does not authorize checker or test edits, network-information access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `connection` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no connection-specific direct guard. Other network APIs were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, connection, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M742-01 remains owner-gated.

**Unit 742 result:** a distinct `connection` boundary is documented. Do not implement M742-01 without owner approval.
