# Unit 603 — performance.timeOrigin boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not access `performance.timeOrigin`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize timeOrigin queries.

`performance.timeOrigin` returns the high-resolution timestamp of the start of the time origin. It is part of the High Resolution Time API. Distinct from U521 `performance.now`. The checker's bans do not name this property. The preview does not query performance.timeOrigin.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`performance.timeOrigin` was re-scanned across those bytes on 2026-12-25. Absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `timeOrigin` pattern.
2. The test module has no timeOrigin fixture. Not a test run.
3. The preview does not query performance.timeOrigin. Updates are ordinary.
4. `SECURITY.md` does not define a timeOrigin policy.

**VERIFIED:** no timeOrigin guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `performance.timeOrigin` access in inline script is not covered by existing bans or by U521. No claim covers performance.now.

## Boundary and threat considerations

The relevant surface is the time origin of the performance timeline. The preview is a static intake page with no need for high-resolution time origins. A scripted query is unnecessary for the current Slice 1 boundary and is not named by the existing forbidden list. timeOrigin can expose page-load timing the intake design does not require.

performance.timeOrigin stays outside Slice 1. A future proposal must separately name why time-origin queries would be required. Do not treat U521 as this property.

Upstream specification and browser support were **NOT RESEARCHED** beyond public MDN summaries for boundary context.

## M603-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `timeOrigin`.
- Add an inert fixture that accesses `performance.timeOrigin` and does not use performance.now.
- Keep a positive control that ordinary updates remain allowed.
- State that lexical checks do not cover performance.now unless that unit is considered.

M603-01 does not authorize checker or test edits, timeOrigin, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `timeOrigin` absence.
- **INFERRED:** no timeOrigin-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** full current specification and compatibility matrix.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M603-01 remains owner-gated.

**Unit 603 result:** a distinct `performance.timeOrigin` boundary is documented. Do not implement M603-01 without owner approval.
