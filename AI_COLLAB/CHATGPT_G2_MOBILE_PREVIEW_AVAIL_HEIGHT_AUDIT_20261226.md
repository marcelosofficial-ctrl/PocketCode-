# Unit 781 — availHeight boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `screen.availHeight`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize availHeight access.

`screen.availHeight` returns the available screen height. It is distinct from U780 `screen.availWidth` and U766 `screen.height`. The preview does not read the available height.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`screen.availHeight` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `availHeight` pattern.
2. The test module has no availHeight fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `availHeight` use.
4. `SECURITY.md` does not define an availHeight policy.

**VERIFIED:** no `screen.availHeight` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `screen.availHeight` read is not covered by U780 or by existing bans. No claim covers `colorDepth` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `screen.availHeight`. Script can read the available height, which can contribute to fingerprinting or layout adaptation. This preview does not read the available height. Reading the available height is not permission to adapt layout or to fingerprint the screen.

`screen.availHeight` stays outside Slice 1. A future proposal must separately name `colorDepth`. Do not treat U780 or ordinary screen access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M781-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `availHeight`.
- Add an inert fixture that reads `screen.availHeight` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `availWidth` or `height` unless those names are added, and do not cover indirect paths.

M781-01 does not authorize checker or test edits, availHeight access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `availHeight` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no availHeight-specific direct guard. `colorDepth` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, availHeight, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M781-01 remains owner-gated.

**Unit 781 result:** a distinct `availHeight` boundary is documented. Do not implement M781-01 without owner approval.
