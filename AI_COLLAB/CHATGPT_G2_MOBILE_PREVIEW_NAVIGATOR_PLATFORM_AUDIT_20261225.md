# Unit 349 — navigator.platform boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `e82a02e32b2b7af9e23b925706d639fcc9433c27`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the platform string. `navigator.platform` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize platform reads. Note: userAgentData was audited as U289.

`navigator.platform` lets script read a legacy platform identifier. That can expose environment details after static checks have passed. It is distinct from userAgentData and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `platform` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `platform` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch platform queries made later.
2. The test module has no platform fixture. Not a test run.
3. The preview script does not access `navigator.platform`.
4. `SECURITY.md` does not define a platform policy.

**VERIFIED:** no `navigator.platform` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.platform` read in inline script is not covered by a platform prohibition. The U289 userAgentData audit does not cover this. No claim covers other environment paths.

## Boundary and threat considerations

The relevant surface is `navigator.platform`. A script can read the legacy platform string. The preview's safety argument depends on no unexpected environment queries beyond the current page session.

Platform stays outside Slice 1. A future proposal must separately name which platform reads may be used and how the no-telemetry boundary remains in force. Do not treat userAgentData as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M349-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `platform`.
- Add an inert fixture that checks for `navigator.platform` without reading.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other environment APIs or indirect paths.

M349-01 does not authorize checker or test edits, platform queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `platform` absence.
- **INFERRED:** no platform-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, platform, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M349-01 remains owner-gated.

**Unit 349 result:** a distinct `navigator.platform` boundary is documented. Do not implement M349-01 without owner approval.
