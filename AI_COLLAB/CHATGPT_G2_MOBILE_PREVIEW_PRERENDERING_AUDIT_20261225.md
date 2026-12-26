# Unit 595 — document.prerendering boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `document.prerendering`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a prerender read.

`document.prerendering` is `true` while the browser has loaded the page before the user opened it. U594 covered `wasDiscarded`, which is a later reload after a discard. This property is the prerender flag. The preview does not read it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.prerendering` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `prerendering` pattern.
2. The test module has no prerendering fixture. Not a test run.
3. The preview does not read `document.prerendering`.
4. `SECURITY.md` does not define a prerender policy.

**VERIFIED:** no `prerendering` guard, fixture, preview read, or SECURITY policy was found.

**INFERRED:** a future `document.prerendering` read is not covered by U594. No claim covers `prerenderingchange`, which was not this property, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.prerendering`. Script can wait until the user actually opens the page, or it can do work before the user arrives. This preview does not ask. A prerender flag is not permission to run or to delay work based on whether the user has opened the page.

`document.prerendering` stays outside Slice 1. A future proposal must separately name `prerenderingchange`. Do not treat U594 as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M595-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `document.prerendering`.
- Add an inert fixture that reads `document.prerendering` and does not read `document.wasDiscarded`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `prerenderingchange` unless that name is added, and do not cover indirect paths.

M595-01 does not authorize checker or test edits, prerender handling, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `prerendering` absence.
- **INFERRED:** no prerendering-specific direct guard. `prerenderingchange` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, prerender, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M595-01 remains owner-gated.

**Unit 595 result:** a distinct `document.prerendering` boundary is documented. Do not implement M595-01 without owner approval.
