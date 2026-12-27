# Unit 788 — pageXOffset boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `window.pageXOffset`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize pageXOffset access.

`window.pageXOffset` is an alias for the horizontal scroll offset. It is distinct from U784 `window.scrollX`. The preview does not read the page offset.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.pageXOffset` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `pageXOffset` pattern.
2. The test module has no pageXOffset fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `pageXOffset` use.
4. `SECURITY.md` does not define a pageXOffset policy.

**VERIFIED:** no `window.pageXOffset` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `window.pageXOffset` read is not covered by U784 or by existing bans. No claim covers `pageYOffset` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.pageXOffset`. Script can read the horizontal page offset, which can contribute to layout observations. This preview does not read the page offset. Reading the page offset is not permission to adapt layout or to observe scrolling.

`window.pageXOffset` stays outside Slice 1. A future proposal must separately name `pageYOffset`. Do not treat U784 or ordinary window access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M788-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `pageXOffset`.
- Add an inert fixture that reads `window.pageXOffset` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `scrollX` or `pageYOffset` unless those names are added, and do not cover indirect paths.

M788-01 does not authorize checker or test edits, pageXOffset access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `pageXOffset` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no pageXOffset-specific direct guard. `pageYOffset` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, pageXOffset, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M788-01 remains owner-gated.

**Unit 788 result:** a distinct `pageXOffset` boundary is documented. Do not implement M788-01 without owner approval.
