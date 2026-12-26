# Unit 416 — document.prerendering boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `document.prerendering`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize prerender detection, and it does not claim the page is or is not prerendered.

`document.prerendering` is true while the browser has loaded the page in the background before the user navigates to it. The page can also listen for `prerenderingchange`. U290 covered the `speculationrules` script type. It did not cover this flag. The preview has no speculation-rules block.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.prerendering` was re-scanned across those bytes on 2026-12-25. `prerenderingchange` was included in the same scan and was also absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `prerendering` pattern.
2. The test module has no prerender fixture. Not a test run.
3. The preview does not read `document.prerendering` and has no `prerenderingchange` listener.
4. `SECURITY.md` does not define a prerender policy.

**VERIFIED:** no prerender-flag guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future read of `document.prerendering` is not covered by U290. No claim covers a host that prerenders the page, which the HTML file cannot prove, or indirect paths.

## Boundary and threat considerations

The relevant surface is the boolean and the `prerenderingchange` event. Script that runs during prerender can do work before the user opens the page. This preview's draft does not exist until someone types, so prerender is not a current feature. A page that later stored or sent data during prerender would be acting before a visit. A browser prerender flag is not permission to run ahead of the user. The Run control stays disabled either way.

Prerender detection stays outside Slice 1. A future proposal must separately name what may run before activation. Do not treat U290 as this flag.

Upstream specification and browser support were **NOT RESEARCHED**.

## M416-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `prerendering`.
- Add an inert fixture that reads `document.prerendering` and does not mention `speculationrules`.
- Keep a positive control that the current preview remains allowed.
- State that a lexical check does not decide whether a future host prerenders the URL.

M416-01 does not authorize checker or test edits, prerender, speculation rules, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `document.prerendering` and `prerenderingchange` absence.
- **INFERRED:** no prerender-flag-specific direct guard.
- **UNKNOWN:** whether a future host would prerender this file.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, prerender, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M416-01 remains owner-gated.

**Unit 416 result:** a distinct `document.prerendering` boundary is documented. Do not implement M416-01 without owner approval.
