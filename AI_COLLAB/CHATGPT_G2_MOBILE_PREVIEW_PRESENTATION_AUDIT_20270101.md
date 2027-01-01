# Unit 1022 — PresentationRequest boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Presentation API. `PresentationRequest` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize presentation.

`new PresentationRequest` lets script request a second screen. That can open a remote presentation after static checks have passed. It is distinct from ordinary window.open or fullscreen.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `PresentationRequest` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `Presentation` pattern. The checker bans window.open. Those checks read the file text. They do not watch presentation requests made later.
2. The test module has no PresentationRequest fixture. Not a test run.
3. The preview script does not construct a `PresentationRequest`.
4. `SECURITY.md` does not define a presentation policy.

**VERIFIED:** no `PresentationRequest` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new PresentationRequest(...)` call in inline script is not covered by a presentation prohibition. The existing window.open ban can still fail if that name appears. No claim covers fullscreen.

## Boundary and threat considerations

The relevant surface is `new PresentationRequest(url)`. A script can display content on a second screen. The preview's safety argument depends on no remote display beyond the current page.

Presentation stays outside Slice 1. A future proposal must separately name which content may be presented and how the single-page boundary remains in force. Do not treat window.open as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1022-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `PresentationRequest`.
- Add an inert fixture that constructs a PresentationRequest without starting it.
- Keep a positive control that the existing window.open ban remains in force.
- State that lexical checks do not cover fullscreen.

M1022-01 does not authorize checker or test edits, presentation, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `PresentationRequest` absence.
- **INFERRED:** no presentation-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, presentation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1022-01 remains owner-gated.

**Unit 1022 result:** a distinct `PresentationRequest` boundary is documented. Do not implement M1022-01 without owner approval.
