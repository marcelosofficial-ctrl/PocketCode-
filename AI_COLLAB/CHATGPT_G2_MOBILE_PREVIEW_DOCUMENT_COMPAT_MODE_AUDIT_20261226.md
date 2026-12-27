# Unit 801 — document.compatMode boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.compatMode`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize document.compatMode access.

`document.compatMode` returns the compatibility mode of the document. It is distinct from U800 `location.origin`. The preview does not read the compat mode.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.compatMode` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `compatMode` pattern.
2. The test module has no document.compatMode fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `compatMode` use.
4. `SECURITY.md` does not define a document.compatMode policy.

**VERIFIED:** no `document.compatMode` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.compatMode` read is not covered by existing bans. No claim covers `document.characterSet` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.compatMode`. Script can read the document compatibility mode, which can contribute to rendering observations. This preview does not read the compat mode. Reading the compat mode is not permission to adapt rendering or to observe document mode.

`document.compatMode` stays outside Slice 1. A future proposal must separately name `document.characterSet`. Do not treat ordinary document access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M801-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `compatMode`.
- Add an inert fixture that reads `document.compatMode` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `characterSet` unless that name is added, and do not cover indirect paths.

M801-01 does not authorize checker or test edits, document.compatMode access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `compatMode` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no document.compatMode-specific direct guard. `document.characterSet` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, document.compatMode, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M801-01 remains owner-gated.

**Unit 801 result:** a distinct `document.compatMode` boundary is documented. Do not implement M801-01 without owner approval.
