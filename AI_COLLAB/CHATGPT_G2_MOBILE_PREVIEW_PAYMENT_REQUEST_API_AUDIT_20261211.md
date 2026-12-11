# Unit 217 — mobile-preview Payment Request API audit

**Date:** 2026-12-11  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `59bad41496025e8f9b8e359f1646827ca22b0d05`  
**Scope:** direct Payment Request API construction, capability probing, payment UI and response lifecycle. Static source/documentation audit only; no payment request, payment handler, account, credential, transaction or external action was invoked.

## Scope and separation

This is distinct from U214 direct Notifications API, U215 Web NFC, U216 motion/orientation sensors, and prior navigation/resource-loading audits. Reviewed direct use of:
- `new PaymentRequest(methodData, details, options)`;
- `PaymentRequest.canMakePayment()` and `PaymentRequest.show()`;
- request lifecycle `abort()`, response `retry()` and `complete()`;
- payment response/address/method-change data paths, including `PaymentResponse.details`, `shippingAddress` and `PaymentMethodChangeEvent`.

Alias/computed/indirect invocation, arbitrary payment-handler registration, payment-method-specific integrations, and HTML iframe delegation/permissions are not claimed as comprehensively covered here.

## Exact source pins

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | `FORBIDDEN_SCRIPT` and HTML/inline-script predicates |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 252 statically counted test methods; Payment Request token/fixture search |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | current static intake preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | security policy |

All four blobs were fetched at the reviewed HEAD and match these pins.

## Verified repository observations

1. The checker's `FORBIDDEN_SCRIPT` tuple (lines 17–28) contains no `PaymentRequest`, payment response, payment handler or payment-method pattern. The tuple is applied to extracted inline-script text at lines 149–155.
2. The HTML checks reject external script and external asset references, but contain no Payment Request API-specific predicate.
3. The focused test file contains 252 statically counted `test_*` methods and no Payment Request API tokens or payment-specific source-mutation fixtures. This is a static count, not a test execution.
4. The 224-line preview contains no Payment Request API, payment response, checkout, or payment-method references.
5. `SECURITY.md` has no payment-UI, payment-handler, checkout-data or transaction-side-effect policy. Its generic credential/logging protections are not a Payment Request-specific control.
6. No current preview payment control or payment workflow is present. The finding is checker coverage, not an assertion that the existing preview initiates payments.

## Finding — Payment Request API is outside explicit checker coverage

**VERIFIED:** no dedicated checker predicate or focused test fixture exists for the scoped API; the current preview does not use it.

**INFERRED:** direct inline-script source mutations constructing `PaymentRequest`, calling `canMakePayment()` or `show()`, and handling payment responses are not rejected by a Payment Request-specific checker rule. This does not establish that a target browser supports the API, that a payment sheet can open in its current context, or that a transaction would complete.

The API is consequential even though user-agent protections exist:
- MDN describes it as secure-context-only and not Baseline across major browsers. It creates a browser-managed payment interface and exchanges data between the page and user agent as the user provides input. `show()` begins that UI; a fulfilled result represents user acceptance of the request, not proof that a merchant backend has settled a charge.
- MDN documents transient user activation for `show()`. The W3C privacy/security section describes activation (e.g. click/press), limits on concurrent payment UI, and rate limiting as protections. The current W3C publication is a Candidate Recommendation Draft (17 November 2026); the 2022 Recommendation remains the latest Recommendation.
- The specification requires user consent before the user agent shares user information (for example, shipping address) with a developer. Payment method and response details remain method-specific data structures; the API itself does not encrypt fields. Payment-method owners' privacy policies and payee disclosure obligations remain relevant.
- `canMakePayment()` may reveal payment-method availability and is identified by W3C as a possible fingerprinting vector; user agents are expected to apply protections such as rate limiting.

These are browser/user-agent controls, not substitutes for the preview's explicit no-payment boundary. No claim is made that calling the constructor alone charges money or that a user-agent payment sheet bypass exists.

## M217-01 — bounded regression proposal (owner-gated)

If Slice 1 must remain payment-free, consider inert source-only checker fixtures for:
- `new PaymentRequest(...)`;
- `request.canMakePayment()`, `request.show()` and `request.abort()`;
- `response.retry()`, `response.complete()` and direct use of response/address/payment-method result fields.

Assert rejection through source-text analysis only. Keep the unmodified preview and benign local UI interactions as positive controls. Do not construct a live request, call payment methods, open a payment sheet, select a payment handler, request/share financial or address data, authenticate, authorize, settle or refund a transaction. Keep patterns specific; do not reject arbitrary occurrences of the word "payment" in comments, documentation or ordinary text. Alias/computed forms and iframe delegation require separate, explicitly scoped coverage.

**Owner gate:** M217-01 is a proposal only. It does not authorize checker/test edits, payment integrations, payment-handler registration, user prompts, financial transactions, browser/device testing, provider/account setup, or runtime/host/storage/transport selection.

## Evidence and limits

- **VERIFIED:** exact branch/source pins; no scoped guard/fixture/current-preview use; 252 static test-method count; no payment-specific SECURITY policy.
- **INFERRED:** direct scoped calls are outside Payment Request-specific checker coverage.
- **UNKNOWN:** target browser support, payment-handler inventory, current browser/payment profile, merchant/payment-method behavior and cross-origin delegation policy.
- **NOT RUN:** checker, Python tests, CI, browser, payment UI, payment handler, transaction, account, credential or device validation.
- **UNCHANGED:** no source/test/preview/SECURITY/deployment edits; no spend, account creation, provider workload, external submission or transaction.
- **OWNER GATE:** M217-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 217 result:** the Payment Request API is a distinct, currently unused browser-managed financial interaction boundary with no explicit checker/test guard. Next: U218 — refresh the live queue and inspect a genuinely separate, unreviewed boundary.
