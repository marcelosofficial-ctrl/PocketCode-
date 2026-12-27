# Unit 811 — document.baseURI boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.baseURI`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize document.baseURI access.

`document.baseURI` returns the base URI of the document. It is distinct from U810 `navigator.doNotTrack` and U804 `document.URL`. The preview does not read the base URI.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.baseURI` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `baseURI` pattern.
2. The test module has no document.baseURI fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `baseURI` use.
4. `SECURITY.md` does not define a document.baseURI policy.

**VERIFIED:** no `document.baseURI` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `document.baseURI` read is not covered by U804 or by existing bans. No claim covers `document.documentElement` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.baseURI`. Script can read the document base URI, which can contribute to URL resolution observations. This preview does not read the base URI. Reading the base URI is not permission to resolve relative URLs or adapt behavior.

`document.baseURI` stays outside Slice 1. A future proposal must separately name `document.documentElement`. Do not treat U804 or ordinary document access as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M811-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `baseURI`.
- Add an inert fixture that reads `document.baseURI` and does not use the value for branching.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `URL` or `documentElement` unless those names are added, and do not cover indirect paths.

M811-01 does not authorize checker or test edits, document.baseURI access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `baseURI` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no document.baseURI-specific direct guard. `document.documentElement` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, document.baseURI, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M811-01 remains owner-gated.

**Unit 811 result:** a distinct `document.baseURI` boundary is documented. Do not implement M811-01 without owner approval.
