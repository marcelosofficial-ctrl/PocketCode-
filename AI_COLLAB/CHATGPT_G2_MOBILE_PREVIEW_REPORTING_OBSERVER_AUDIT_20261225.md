# Unit 303 — ReportingObserver boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not observe reports. `ReportingObserver` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize report observation.

`new ReportingObserver` lets script receive deprecation, intervention, or crash reports. That can collect diagnostic data after static checks have passed. It is distinct from ordinary event listeners and from the existing network bans.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `ReportingObserver` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `ReportingObserver` pattern. The checker bans network APIs. Those checks read the file text. They do not watch observers created later.
2. The test module has no ReportingObserver fixture. Not a test run.
3. The preview script does not create a `ReportingObserver`.
4. `SECURITY.md` does not define a reporting-observer policy.

**VERIFIED:** no `ReportingObserver` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new ReportingObserver(...)` call in inline script is not covered by an observer prohibition. The existing network bans can still fail if those names appear in the source text. No claim covers other observers or indirect paths.

## Boundary and threat considerations

The relevant surface is `new ReportingObserver(callback)`. A script can collect deprecation or intervention reports. The preview's safety argument depends on no telemetry beyond the current page.

Reporting observation stays outside Slice 1. A future proposal must separately name which reports are allowed and how the no-telemetry boundary remains in force. Do not treat the network bans as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M303-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `ReportingObserver`.
- Add an inert fixture that creates an observer without observing reports.
- Keep a positive control that the existing network bans remain in force.
- State that lexical checks do not cover other observers or indirect paths.

M303-01 does not authorize checker or test edits, reporting observation, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `ReportingObserver` absence.
- **INFERRED:** no reporting-observer-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, observer, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M303-01 remains owner-gated.

**Unit 303 result:** a distinct `ReportingObserver` boundary is documented. Do not implement M303-01 without owner approval.
