# Unit 358 — navigator.appCodeName boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `427b6abbcaa9971c0418cab0bc29544dd290d702`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the app code name. `navigator.appCodeName` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize app-code-name reads. Note: userAgentData was audited as U289; platform was audited as U349; appName was audited as U352; vendor was audited as U354; product was audited as U355.

`navigator.appCodeName` lets script read a legacy code-name string. That can expose environment details after static checks have passed. It is distinct from the other environment strings and from file inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `appCodeName` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `appCodeName` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch app-code-name queries made later.
2. The test module has no appCodeName fixture. Not a test run.
3. The preview script does not access `navigator.appCodeName`.
4. `SECURITY.md` does not define an app-code-name policy.

**VERIFIED:** no `navigator.appCodeName` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.appCodeName` read in inline script is not covered by an app-code-name prohibition. The prior environment-string audits do not cover this. No claim covers other environment paths.

## Boundary and threat considerations

The relevant surface is `navigator.appCodeName`. A script can read the code-name string. The preview's safety argument depends on no unexpected environment queries beyond the current page session.

App code name stays outside Slice 1. A future proposal must separately name which app-code-name reads may be used and how the no-telemetry boundary remains in force. Do not treat the other environment properties as this one.

Upstream specification and browser support were **NOT RESEARCHED**.

## M358-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `appCodeName`.
- Add an inert fixture that checks for `navigator.appCodeName` without reading.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other environment APIs or indirect paths.

M358-01 does not authorize checker or test edits, app-code-name queries, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `appCodeName` absence.
- **INFERRED:** no appCodeName-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, appCodeName, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M358-01 remains owner-gated.

**Unit 358 result:** a distinct `navigator.appCodeName` boundary is documented. Do not implement M358-01 without owner approval.
