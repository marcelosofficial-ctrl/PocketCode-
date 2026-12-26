# Unit 692 — computedStyleMap boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `computedStyleMap`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a computed-style map.

`element.computedStyleMap()` returns typed computed CSS values. `getComputedStyle` was not this method. The preview does not call `computedStyleMap`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`computedStyleMap` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `computedStyleMap` pattern.
2. The test module has no computedStyleMap fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `computedStyleMap` call.
4. `SECURITY.md` does not define a computed-style-map policy.

**VERIFIED:** no `computedStyleMap` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `computedStyleMap()` call is not covered by a `getComputedStyle` check that does not exist in these bytes. No claim covers `getComputedStyle` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `computedStyleMap`. Script can read the painted size, position-related values, and visibility of the draft after CSS runs. This preview does not read a style map. A computed style map is not permission to inspect layout.

`computedStyleMap` stays outside Slice 1. A future proposal must separately name `getComputedStyle`. Do not treat a stylesheet as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M692-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `computedStyleMap`.
- Add an inert fixture that calls `computedStyleMap` and does not call `getComputedStyle`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `getComputedStyle` unless that name is added, and do not cover indirect paths.

M692-01 does not authorize checker or test edits, style reads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `computedStyleMap` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no computedStyleMap-specific direct guard. `getComputedStyle` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, CSS, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M692-01 remains owner-gated.

**Unit 692 result:** a distinct `computedStyleMap` boundary is documented. Do not implement M692-01 without owner approval.
