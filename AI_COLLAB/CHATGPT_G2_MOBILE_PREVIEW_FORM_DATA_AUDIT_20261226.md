# Unit 716 — FormData boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `FormData`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a FormData object.

`new FormData(form)` collects name/value pairs from a form or builds them manually. It is distinct from the preview's file-input inventory, which records only names and sizes. The preview does not construct FormData.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`FormData` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `FormData` pattern.
2. The test module has no FormData fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `FormData` use.
4. `SECURITY.md` does not define a FormData policy.

**VERIFIED:** no `FormData` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new FormData(...)` call is not covered by the file-input checks. No claim covers `Blob` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `FormData`. A FormData object can hold file contents or draft text that could later be sent. This preview records only filename and size. Constructing FormData is not permission to package file contents or draft text for transmission.

`FormData` stays outside Slice 1. A future proposal must separately name `Blob`. Do not treat the file-input inventory as this object.

Upstream specification and browser support were **NOT RESEARCHED**.

## M716-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `FormData`.
- Add an inert fixture that constructs `FormData` and does not call `fetch(` or read file bytes.
- Keep a positive control that the current file-input inventory remains allowed.
- State that lexical checks do not cover `Blob` unless that name is added, and do not cover indirect paths.

M716-01 does not authorize checker or test edits, FormData, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `FormData` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no FormData-specific direct guard. `Blob` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, form, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M716-01 remains owner-gated.

**Unit 716 result:** a distinct `FormData` boundary is documented. Do not implement M716-01 without owner approval.
