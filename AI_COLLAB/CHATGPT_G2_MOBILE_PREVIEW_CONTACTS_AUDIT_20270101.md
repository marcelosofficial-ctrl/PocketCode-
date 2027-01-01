# Unit 1018 — navigator.contacts boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the Contact Picker API. `navigator.contacts` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize contact access.

`navigator.contacts.select` lets script request device contacts. That can import personal data after static checks have passed. It is distinct from ordinary form inputs.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `contacts` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `contacts` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch contact requests made later.
2. The test module has no contacts fixture. Not a test run.
3. The preview script does not access `navigator.contacts`.
4. `SECURITY.md` does not define a contacts policy.

**VERIFIED:** no `contacts` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.contacts.select(...)` call in inline script is not covered by a contacts prohibition. The existing bans can still fail if those names appear. No claim covers ordinary form handling.

## Boundary and threat considerations

The relevant surface is `navigator.contacts.select`. A script can obtain names, emails, and phone numbers. The preview's safety argument depends on no personal-data import beyond the current page.

Contact picker stays outside Slice 1. A future proposal must separately name which contact fields may be requested and how the no-import boundary remains in force. Do not treat form inputs as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1018-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `contacts`.
- Add an inert fixture that checks for `navigator.contacts` without calling select.
- Keep a positive control that the existing form handling remains allowed.
- State that lexical checks do not cover ordinary inputs.

M1018-01 does not authorize checker or test edits, contacts, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `contacts` absence.
- **INFERRED:** no contacts-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, contacts, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1018-01 remains owner-gated.

**Unit 1018 result:** a distinct `navigator.contacts` boundary is documented. Do not implement M1018-01 without owner approval.
