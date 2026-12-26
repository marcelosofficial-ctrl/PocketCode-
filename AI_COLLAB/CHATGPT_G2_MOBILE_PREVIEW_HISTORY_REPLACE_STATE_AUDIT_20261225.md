# Unit 672 — history.replaceState boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `history.replaceState`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a history replace.

`history.replaceState(state, unused, url)` overwrites the current session-history entry. U671 covered `history.pushState`, which adds an entry. This method replaces the current one. The preview does not call it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`history.replaceState` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `replaceState` pattern.
2. The test module has no replaceState fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `history.replaceState` call.
4. `SECURITY.md` does not define a replaceState policy.

**VERIFIED:** no `replaceState` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `history.replaceState` call is not covered by U671. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `history.replaceState`. Script can overwrite the current history entry so the back button skips the URL the user actually opened, and it can store state there. This preview does not replace history. A replaceState call is not permission to rewrite the current entry.

`history.replaceState` stays outside Slice 1. A future proposal must keep it separate from `pushState`. Do not treat U671 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M672-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `replaceState`.
- Add an inert fixture that calls `history.replaceState` and does not call `history.pushState`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M672-01 does not authorize checker or test edits, history changes, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `replaceState` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no replaceState-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, history, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M672-01 remains owner-gated.

**Unit 672 result:** a distinct `history.replaceState` boundary is documented. Do not implement M672-01 without owner approval.
