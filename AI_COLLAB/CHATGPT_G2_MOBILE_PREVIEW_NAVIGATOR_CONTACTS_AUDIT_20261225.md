# Unit 329 — navigator.contacts boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `76963111609529f681ac502b0a7871eff02fba94`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Contact Picker API. `navigator.contacts` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize contact selection.

`navigator.contacts.select` lets script request the user to pick contacts. That can expose contact data after static checks have passed. It is distinct from ordinary file inputs and from share.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `navigator.contacts` was re-scanned on 2026-12-25 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `contacts` or `ContactPicker` pattern. The checker bans certain APIs. Those checks read the file text. They do not watch contact selections made later.
2. The test module has no contacts fixture. Not a test run.
3. The preview script does not access `navigator.contacts`.
4. `SECURITY.md` does not define a contact-picker policy.

**VERIFIED:** no `navigator.contacts` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.contacts.select(...)` call in inline script is not covered by a contacts prohibition. Existing file-picker checks do not cover this. No claim covers other contact paths.

## Boundary and threat considerations

The relevant surface is `navigator.contacts.select`. A script can prompt for contacts and receive selected data. The preview's safety argument depends on no unexpected personal-data access beyond the current page session.

Contact Picker stays outside Slice 1. A future proposal must separately name which contact access may be used and how the no-telemetry boundary remains in force. Do not treat file inputs as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M329-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `contacts` or `ContactPicker`.
- Add an inert fixture that checks for `navigator.contacts` without selecting contacts.
- Keep a positive control that the existing page code remains allowed.
- State that lexical checks do not cover other contact APIs or indirect paths.

M329-01 does not authorize checker or test edits, contact access, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.contacts` absence.
- **INFERRED:** no contacts-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, contacts, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M329-01 remains owner-gated.

**Unit 329 result:** a distinct `navigator.contacts` boundary is documented. Do not implement M329-01 without owner approval.
