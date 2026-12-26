# Unit 401 — location.replace boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `location.replace`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize replacing the current document.

`location.replace(url)` navigates to a URL and removes the current entry from session history. The user cannot come back to this page with the Back button. That is distinct from U400 `location.reload`, which stays on this URL, and from U294 `history.pushState`, which does not load a new document. `location.assign` was not this unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`location.replace` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `location.replace` pattern.
2. The test module has no `location.replace` fixture. Not a test run.
3. The preview does not navigate. It has no scripted URL change.
4. `SECURITY.md` does not define a `location.replace` policy.

**VERIFIED:** no `location.replace` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `location.replace(url)` call in inline script is not covered by the reload audit or by the `fetch(` ban. Assigning `location.href` is a different spelling and was not this unit. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `location.replace(url)`. The URL can be another origin. The navigation sends a request and unloads this document, which discards the draft. Because the history entry is replaced, the user cannot return with Back. A script could also put draft text into a query string. A browser location object is not permission to leave the page or to attach the draft to a URL.

`location.replace` stays outside Slice 1. A future proposal must separately name the destination and whether any draft text may be placed in the URL. Do not treat U400 or U294 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M401-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `location.replace`.
- Add an inert fixture that replaces the location with a relative URL and does not call `reload` or `fetch(`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `location.href` or `location.assign` unless those units are added, and do not cover indirect paths.

M401-01 does not authorize checker or test edits, navigation, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `location.replace` absence.
- **INFERRED:** no location.replace-specific direct guard. `location.assign` and `location.href` were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, navigation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M401-01 remains owner-gated.

**Unit 401 result:** a distinct `location.replace` boundary is documented. Do not implement M401-01 without owner approval.
