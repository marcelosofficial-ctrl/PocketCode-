# Unit 816 — document.images boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.images`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize document.images access.

`document.images` returns a collection of image elements. It is distinct from U815 `document.forms`. The preview does not access the images collection.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.images` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `images` pattern.
2. The test module has no document.images fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `images` use.
4. `SECURITY.md` does not define a document.images policy.

**VERIFIED:** no `document.images` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.images` access is not covered by U815 or by existing bans. No claim covers `document.links` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.images`. Script can access the images collection, which can contribute to media observations. This preview does not access the images collection. Accessing the images collection is not permission to inspect or manipulate images.

`document.images` stays outside Slice 1. A future proposal must separately name `document.links`. Do not treat U815 or ordinary document access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M816-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `images`.
- Add an inert fixture that reads `document.images` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `forms` or `links` unless those names are added, and do not cover indirect paths.

M816-01 does not authorize checker or test edits, document.images access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `images` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no document.images-specific direct guard. `document.links` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, document.images, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M816-01 remains owner-gated.

**Unit 816 result:** a distinct `document.images` boundary is documented. Do not implement M816-01 without owner approval.
