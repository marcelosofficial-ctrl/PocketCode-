# Unit 815 — document.forms boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.forms`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize document.forms access.

`document.forms` returns a collection of form elements. It is distinct from U814 `document.head`. The preview does not access the forms collection.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.forms` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `forms` pattern.
2. The test module has no document.forms fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `forms` use.
4. `SECURITY.md` does not define a document.forms policy.

**VERIFIED:** no `document.forms` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.forms` access is not covered by U814 or by existing bans. No claim covers `document.images` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.forms`. Script can access the forms collection, which can contribute to form observations or interactions. This preview does not access the forms collection. Accessing the forms collection is not permission to read or submit forms.

`document.forms` stays outside Slice 1. A future proposal must separately name `document.images`. Do not treat U814 or ordinary document access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M815-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `forms`.
- Add an inert fixture that reads `document.forms` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `head` or `images` unless those names are added, and do not cover indirect paths.

M815-01 does not authorize checker or test edits, document.forms access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `forms` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no document.forms-specific direct guard. `document.images` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, document.forms, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M815-01 remains owner-gated.

**Unit 815 result:** a distinct `document.forms` boundary is documented. Do not implement M815-01 without owner approval.
