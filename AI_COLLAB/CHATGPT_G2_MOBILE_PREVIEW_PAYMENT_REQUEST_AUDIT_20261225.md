# Unit 669 — PaymentRequest boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `PaymentRequest`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a payment request.

`new PaymentRequest(methods, details)` asks the user to pay. `PaymentResponse` was not this constructor. The preview does not construct a `PaymentRequest`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`PaymentRequest` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `PaymentRequest` pattern.
2. The test module has no PaymentRequest fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `PaymentRequest` use.
4. `SECURITY.md` does not define a payment policy.

**VERIFIED:** no `PaymentRequest` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new PaymentRequest` call is not covered by a form submit that does not exist in these bytes. No claim covers `PaymentResponse` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `PaymentRequest`. A sheet can ask for a card, a shipping address, or a payer email. That is not the draft, and this preview does not sell anything. A payment request is not permission to open a payment sheet.

`PaymentRequest` stays outside Slice 1. A future proposal must separately name `PaymentResponse`. Do not treat a button as this constructor.

Upstream specification and browser support were **NOT RESEARCHED**.

## M669-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `PaymentRequest`.
- Add an inert fixture that constructs a `PaymentRequest` and does not read `PaymentResponse`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `PaymentResponse` unless that name is added, and do not cover indirect paths.

M669-01 does not authorize checker or test edits, payments, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `PaymentRequest` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no PaymentRequest-specific direct guard. `PaymentResponse` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, payments, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M669-01 remains owner-gated.

**Unit 669 result:** a distinct `PaymentRequest` boundary is documented. Do not implement M669-01 without owner approval.
