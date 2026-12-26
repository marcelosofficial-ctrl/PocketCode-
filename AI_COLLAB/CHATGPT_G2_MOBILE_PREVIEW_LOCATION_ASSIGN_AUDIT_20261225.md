# Unit 408 — location.assign boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `location.assign`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize navigation away from the current page.

`location.assign(url)` navigates to a new URL and adds an entry to the session history. It is distinct from U400 `location.reload` (same document) and U401 `location.replace` (replaces the current history entry). The checker's `fetch(` ban does not match `location.assign`. Assigning to `location.href` was not this unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`location.assign` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `location.assign` pattern. It does forbid `\bfetch\s*\(`.
2. The test module has no assign fixture. Not a test run.
3. The preview does not navigate. The draft stays in the textarea until the page is actually left.
4. `SECURITY.md` does not define an assign policy.

**VERIFIED:** no assign guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `location.assign(url)` call in inline script is not covered by the `fetch(` ban, U400, or U401. No claim covers `location.href` assignment or indirect paths.

## Boundary and threat considerations

The relevant surface is `location.assign(url)`. The call leaves the current document, discarding the in-memory draft, file list, and status text. It can also trigger a network navigation. The preview's contract is that the draft exists only in the page. A scripted assign is a way to abandon that draft and is not named by the existing forbidden list or prior location units.

`location.assign` stays outside Slice 1. A future proposal must separately name whether navigation may discard the draft. Do not treat U400, U401, or the fetch ban as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M408-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `location.assign`.
- Add an inert fixture that calls `assign()` and does not call `fetch(`, `reload`, or `replace`.
- Keep a positive control that the existing Clear handler remains allowed.
- State that lexical checks do not cover `location.href` or indirect paths.

M408-01 does not authorize checker or test edits, navigation, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `location.assign` absence; `fetch(` ban exists.
- **INFERRED:** no assign-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, navigation, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M408-01 remains owner-gated.

**Unit 408 result:** a distinct `location.assign` boundary is documented. Do not implement M408-01 without owner approval.
