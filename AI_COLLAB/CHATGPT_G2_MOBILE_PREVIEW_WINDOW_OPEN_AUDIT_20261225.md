# Unit 281 — window.open boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `window.open`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a popup or a second browsing context.

`window.open` creates another window or tab and returns a handle to it. That is distinct from U252 Document Picture-in-Picture, U274 Fenced Frames, and U249 Presentation. The checker's ban on an `iframe` with a `src` does not match `window.open`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and HTML asset check |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `window.open` was re-scanned on 2026-12-25. A separate same-day search also found no `target="_blank"` in the four files. That attribute is noted only as absent; it is not this unit's full scope.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `window.open` pattern. The HTML check matches `iframe`, `img`, and `link` with `src` or `href`. It does not match `window.open`.
2. The test module has no `window.open` fixture for a URL, a feature string, or a returned window handle. Not a test run.
3. The preview does not call `window.open`. It has no `target="_blank"` link in the scanned text.
4. `SECURITY.md` does not define a popup or auxiliary-browsing-context policy.

**VERIFIED:** no `window.open` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future direct `window.open` call in inline script is not covered by a popup-specific prohibition. The iframe-with-src rule does not supply that coverage. No claim covers `window.open` reached through an alias, or a future `target` attribute that does not contain the scanned spelling.

## Boundary and threat considerations

The relevant surface is `window.open(url, target, features)`. It can navigate another window to a URL, open a small popup, or retain a handle that scripts the new document when the origin matches. A handle without `noopener` can also let the new page reach back to the opener. None of that is an intake feature. A browser popup blocker is not an application decision to open a second context or to put the draft in it.

`window.open` stays outside Slice 1. A future proposal must separately name the URL, whether a handle is retained, and whether draft text may be copied across. Do not treat Fenced Frames or Document Picture-in-Picture as this call.

Upstream specification and browser support were **NOT RESEARCHED**.

## M281-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `window.open`.
- Add an inert fixture that opens a blank URL and reads the return value.
- Keep a positive control that the current single page remains allowed.
- State that lexical checks do not cover every `target` attribute unless that pattern is added, and do not cover indirect paths.

M281-01 does not authorize checker or test edits, popups, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `window.open` absence. `target="_blank"` was also absent in the same four-file scan.
- **INFERRED:** no `window.open`-specific direct guard.
- **UNKNOWN:** browser popup policy and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, popup, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M281-01 remains owner-gated.

**Unit 281 result:** a distinct `window.open` boundary is documented. Do not implement M281-01 without owner approval.
