# Unit 1111 — PaymentRequest.show boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use PaymentRequest.show. `show` is absent from the checker, tests, preview, and `SECURITY.md` in a payment context. This audit does not authorize payment sheets.

`request.show` lets script open the browser payment UI. That can collect payment details after static checks have passed. It is distinct from ordinary form fields.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `show` was re-scanned on 2027-01-01 and remains absent in a payment context.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no payment `show` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch payment-show calls made later.
2. The test module has no PaymentRequest.show fixture. Not a test run.
3. The preview script does not call `request.show`.
4. `SECURITY.md` does not define a payment-show policy.

**VERIFIED:** no PaymentRequest.show guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `request.show()` call in inline script is not covered by a PaymentRequest.show prohibition. The existing bans can still fail if those names appear. No claim covers ordinary form fields.

## Boundary and threat considerations

The relevant surface is `request.show`. A script can open the payment sheet. The preview's safety argument depends on no payment UI beyond the current page.

PaymentRequest.show stays outside Slice 1. A future proposal must separately name which show calls may be used and how the no-payment-UI boundary remains in force. Do not treat ordinary form fields as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1111-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for payment `show`.
- Add an inert fixture that checks for `request.show` without calling it.
- Keep a positive control that the existing form fields remain allowed.
- State that lexical checks do not cover ordinary form fields.

M1111-01 does not authorize checker or test edits, PaymentRequest.show, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; PaymentRequest.show absence.
- **INFERRED:** no PaymentRequest.show-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, PaymentRequest.show, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1111-01 remains owner-gated.

**Unit 1111 result:** a distinct PaymentRequest.show boundary is documented. Do not implement M1111-01 without owner approval.
