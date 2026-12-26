# Unit 400 — location.reload boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `location.reload`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize reloading the page.

`location.reload` loads the current document again. The in-memory draft is discarded. That is distinct from U393 history traversal, which moves to another history entry, and from U401 `location.replace`, which navigates to a URL. The checker's `fetch(` ban does not match `location.reload`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`location.reload` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `location.reload` pattern. It does forbid `\bfetch\s*\(`.
2. The test module has no reload fixture. Not a test run.
3. The preview does not reload itself. The draft stays in the textarea until the page is actually left.
4. `SECURITY.md` does not define a reload policy.

**VERIFIED:** no reload guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `location.reload()` call in inline script is not covered by the `fetch(` ban or by U393. The `forceGet` argument was not a separate scan. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `location.reload()` and `location.reload(true)`. Either call drops the textarea value, the in-memory file list, and any status text. It can also force a network revalidation. The preview's contract is that the draft exists only in the page. A scripted reload is a way to destroy that draft without the Clear button, and a forced reload is a network request the `fetch(` ban does not name.

`location.reload` stays outside Slice 1. A future proposal must separately name whether a reload may discard the draft. Do not treat U393 or the fetch ban as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M400-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `location.reload`.
- Add an inert fixture that calls `reload()` and does not call `fetch(` or `history.back`.
- Keep a positive control that the existing Clear handler, which assigns `textarea.value`, remains allowed.
- State that lexical checks do not cover indirect paths.

M400-01 does not authorize checker or test edits, reloads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `location.reload` absence; `fetch(` ban exists.
- **INFERRED:** no reload-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, reload, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M400-01 remains owner-gated.

**Unit 400 result:** a distinct `location.reload` boundary is documented. Do not implement M400-01 without owner approval.
