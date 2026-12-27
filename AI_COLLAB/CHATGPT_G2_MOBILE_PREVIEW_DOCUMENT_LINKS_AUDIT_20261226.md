# Unit 817 — document.links boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.links`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize document.links access.

`document.links` returns a collection of link elements. It is distinct from U816 `document.images`. The preview does not access the links collection.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.links` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `links` pattern.
2. The test module has no document.links fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `links` use.
4. `SECURITY.md` does not define a document.links policy.

**VERIFIED:** no `document.links` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.links` access is not covered by U816 or by existing bans. No claim covers other document collections as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.links`. Script can access the links collection, which can contribute to navigation observations. This preview does not access the links collection. Accessing the links collection is not permission to inspect or follow links.

`document.links` stays outside Slice 1. A future proposal must separately name related document collections. Do not treat U816 or ordinary document access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M817-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `links`.
- Add an inert fixture that reads `document.links` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `images` unless that name is added, and do not cover indirect paths.

M817-01 does not authorize checker or test edits, document.links access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `links` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no document.links-specific direct guard. Related document collections were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, document.links, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M817-01 remains owner-gated.

**Unit 817 result:** a distinct `document.links` boundary is documented. Do not implement M817-01 without owner approval.
