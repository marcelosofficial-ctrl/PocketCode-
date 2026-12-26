# Unit 730 — document.cookie boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `document.cookie`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize cookie access.

`document.cookie` can be read or written to set or retrieve cookies. The checker's `localStorage` and `sessionStorage` bans do not match this property. The preview does not access cookies.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.cookie` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it. It does forbid `localStorage` and `sessionStorage`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `document.cookie` pattern. It does forbid `localStorage` and `sessionStorage`.
2. The test module has no document.cookie fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `document.cookie` use.
4. `SECURITY.md` does not define a document.cookie policy.

**VERIFIED:** no `document.cookie` guard, fixture, preview use, or SECURITY policy was found. The storage bans exist.

**INFERRED:** a future `document.cookie` read or write is not covered by the storage bans. No claim covers other cookie mechanisms as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.cookie`. Script can read or write cookies that could hold the draft or identifiers. This preview does not access cookies. Accessing cookies is not permission to store the draft outside the page.

`document.cookie` stays outside Slice 1. A future proposal must keep it separate from `localStorage` and `sessionStorage`. Do not treat the storage bans as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M730-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `document.cookie`.
- Add an inert fixture that reads or writes `document.cookie` and does not use `localStorage` or `sessionStorage`.
- Keep the existing storage bans. Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other cookie mechanisms unless those names are added, and do not cover indirect paths.

M730-01 does not authorize checker or test edits, cookie access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `document.cookie` absence from `FORBIDDEN_SCRIPT`; storage bans exist.
- **INFERRED:** no document.cookie-specific direct guard. Other cookie mechanisms were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, cookie, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M730-01 remains owner-gated.

**Unit 730 result:** a distinct `document.cookie` boundary is documented. Do not implement M730-01 without owner approval.
