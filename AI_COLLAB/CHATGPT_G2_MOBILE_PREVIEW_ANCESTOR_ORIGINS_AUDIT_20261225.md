# Unit 632 — location.ancestorOrigins boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `location.ancestorOrigins`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize an ancestor-origins read.

`location.ancestorOrigins` is the list of parent origins when this page is framed. U463 covered `window.parent`. A frames file already exists and is not this list. The preview does not read ancestor origins.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`ancestorOrigins` was re-scanned across those bytes on 2026-12-26. A follow-up of these pins found no `<iframe` in the preview.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `ancestorOrigins` pattern.
2. The test module has no ancestorOrigins fixture. Not a test run.
3. The preview does not read `location.ancestorOrigins` and has no `<iframe`.
4. `SECURITY.md` does not define an ancestor-origins policy.

**VERIFIED:** no `ancestorOrigins` guard, fixture, preview read, or SECURITY policy was found.

**INFERRED:** a future `location.ancestorOrigins` read is not covered by U463. No claim covers `document.referrer` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `ancestorOrigins`. If the preview is later embedded, the list names the sites that framed it. Script can then change what it shows. This preview is not framed. Ancestor origins are not permission to detect the embedding site.

`location.ancestorOrigins` stays outside Slice 1. A future proposal must separately name `document.referrer`. Do not treat U463 as this list.

Upstream specification and browser support were **NOT RESEARCHED**.

## M632-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `ancestorOrigins`.
- Add an inert fixture that reads `location.ancestorOrigins` and does not read `window.parent` or `document.referrer`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `document.referrer` unless that name is added, and do not cover indirect paths.

M632-01 does not authorize checker or test edits, ancestor detection, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `ancestorOrigins` absence; no `<iframe` in the preview.
- **INFERRED:** no ancestorOrigins-specific direct guard. `document.referrer` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, frames, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M632-01 remains owner-gated.

**Unit 632 result:** a distinct `location.ancestorOrigins` boundary is documented. Do not implement M632-01 without owner approval.
