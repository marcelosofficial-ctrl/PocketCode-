# Unit 253 — WebOTP API boundary audit

Date: 2026-12-24  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use the WebOTP API. The checker has no `OTPCredential` pattern, the tests have no OTP fixture, and `SECURITY.md` has no SMS one-time-code policy. The checker scans inline script text only.

WebOTP is a distinct SMS-bound credential boundary. A page can ask the browser to read a one-time code from a formatted SMS and fill it into a credential request. That is separate from U227 WebAuthn / Credential Management, which covered public-key and stored credentials, not SMS OTP retrieval. It is unused in the preview, and this audit does not authorize it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `OTPCredential` pattern. It does not specially name `navigator.credentials.get` with an `otp` member.
2. The test module has no inspected `OTPCredential` identifier and no fixture for an SMS code, transport `sms`, or aborting the request. Not a test run.
3. The preview has no login form, no one-time-code field, and no credential request.
4. `SECURITY.md` requires credential separation before public execution. It does not define an SMS OTP, telephony, or one-time-code retrieval policy.

**VERIFIED:** no WebOTP-specific guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future direct `OTPCredential` request in inline script is not covered by an OTP-specific prohibition. U227 does not establish that coverage. Other predicates may still reject some mutations. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.credentials.get({ otp: { transport: ["sms"] } })`, the `OTPCredential` result, and its `code`. The browser mediates an SMS that must be addressed to the page origin. The code is an authentication secret for its lifetime. A browser prompt is not an application decision to collect SMS, to retain the code, or to send it anywhere. This preview has no account login.

SMS OTP stays outside Slice 1. A future proposal must separately name the relying origin, code lifetime, whether the code may be logged or stored, and the abort path. Do not treat WebAuthn coverage as SMS coverage.

Upstream specification and browser support were **NOT RESEARCHED**.

## M253-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `OTPCredential`.
- Add an inert fixture for `credentials.get` with an `otp` / `sms` transport.
- Keep a positive control that the existing source editor remains allowed.
- State that lexical checks do not cover indirect paths.

M253-01 does not authorize checker or test edits, SMS retrieval, login, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; identifier absence in the four files.
- **INFERRED:** no WebOTP-specific direct guard in the checker tuple.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, SMS, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M253-01 remains owner-gated.

**Unit 253 result:** a distinct WebOTP / SMS one-time-code boundary is documented. Do not implement M253-01 without owner approval.
