# Unit 273 — titlebar-area CSS boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only. This closes the CSS gap left by U266.

## Executive finding

The pinned preview does not use the CSS `titlebar-area-*` environment variables. The substring `titlebar-area` is absent from the checker, tests, preview, and `SECURITY.md`. U266 covered the JavaScript `navigator.windowControlsOverlay` API only and explicitly did not scan these CSS variables. This audit does not authorize title-bar layout.

These variables (`titlebar-area-x`, `titlebar-area-y`, `titlebar-area-width`, `titlebar-area-height`) describe the installed-app title-bar rectangle. They are a stylesheet surface, not a script call.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and style/HTML checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview, including CSS |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `titlebar-area` was re-scanned across all four files on 2026-12-25.

## Verified repository observations

1. The checker has no `titlebar-area` pattern. Its layout checks cover the preview's own header, file rows, and the 560px breakpoint. They do not name title-bar environment variables.
2. The test module has no `titlebar-area` fixture. Not a test run.
3. The preview CSS does not call `env(titlebar-area-x)` or the other three variables. The header is an ordinary flex row.
4. `SECURITY.md` does not define a title-bar CSS policy.

**VERIFIED:** no title-bar CSS guard, fixture, preview use, or SECURITY policy was found. U266 remains a separate JavaScript finding.

**INFERRED:** a future `env(titlebar-area-width)` in the preview stylesheet is not covered by a dedicated prohibition. No claim covers other `env()` variables, such as `safe-area-inset-*`, which were not this scan.

## Boundary and threat considerations

Reading title-bar geometry in CSS lets an installed desktop window paint into the area beside the minimize, maximize, and close controls. Wrong layout can cover those controls. The values also describe the installed window. This phone-first preview does not need them. A stylesheet is not an application decision to become an installed desktop app.

Title-bar CSS stays outside Slice 1. A future proposal must separately name the display mode and which rectangle may be read. Do not treat U266 as coverage of these variables, and do not treat this unit as coverage of `safe-area-inset-*`.

Upstream specification and browser support were **NOT RESEARCHED**.

## M273-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `titlebar-area-` in the HTML file, not only in script text.
- Add an inert fixture that uses `env(titlebar-area-width)`.
- Keep a positive control that the existing header layout remains allowed.
- State that lexical checks do not cover other `env()` names unless added separately.

M273-01 does not authorize checker or test edits, an installed title bar, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `titlebar-area` absence in all four files.
- **INFERRED:** no title-bar CSS direct guard. Other `env()` names were not scanned.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, overlay, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M273-01 remains owner-gated.

**Unit 273 result:** the CSS title-bar rectangle is documented separately from U266. Do not implement M273-01 without owner approval.
