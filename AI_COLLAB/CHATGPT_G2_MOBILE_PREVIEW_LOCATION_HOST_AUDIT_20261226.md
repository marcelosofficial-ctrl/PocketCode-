# Unit 794 — location.host boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `location.host`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize location.host access.

`location.host` returns the hostname and port of the current URL. It is distinct from U793 `location.protocol` and U709 `location.href`. The preview does not read the host.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`location.host` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `host` pattern for the location property.
2. The test module has no location.host fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `host` use.
4. `SECURITY.md` does not define a location.host policy.

**VERIFIED:** no `location.host` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `location.host` read is not covered by U793 or by existing bans. No claim covers `location.hostname` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `location.host`. Script can read the host and port, which can contribute to origin observations. This preview does not read the host. Reading the host is not permission to adapt behavior based on the origin or to inspect the full URL.

`location.host` stays outside Slice 1. A future proposal must separately name `location.hostname`. Do not treat U793 or ordinary location access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M794-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `host`.
- Add an inert fixture that reads `location.host` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `protocol` or `hostname` unless those names are added, and do not cover indirect paths.

M794-01 does not authorize checker or test edits, location.host access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `host` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no location.host-specific direct guard. `location.hostname` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, location.host, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M794-01 remains owner-gated.

**Unit 794 result:** a distinct `location.host` boundary is documented. Do not implement M794-01 without owner approval.
