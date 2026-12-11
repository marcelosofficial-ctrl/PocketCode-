# Unit 227 — Credential Management and Web Authentication API audit

**Date:** 2026-12-11  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `c1648dd27c905ab27445cac6c62bb994062e871f`  
**Scope:** direct `navigator.credentials` operations and the WebAuthn public-key credential path. Static repository review only; no credential prompt, password/passkey, authenticator, OTP, identity provider, or account interaction was initiated.

## Scope and separation

This audit examines the browser-mediated credential surface exposed through `navigator.credentials`, with emphasis on:
- `CredentialsContainer.get()`, `create()`, `store()` and `preventSilentAccess()`;
- public-key authentication and registration through `get({ publicKey })` and `create({ publicKey })`;
- the credential response objects and metadata exposed through `PublicKeyCredential` and authenticator response interfaces.

This is distinct from U214's Notifications permission/display, U217's Payment Request API, U212's media capture, and U213's physical USB/Bluetooth/HID device access. WebAuthn can use a platform or external authenticator, but this audit does not repeat the generic peripheral API inventory: it focuses on the origin-bound authentication ceremony and the credential result exposed to the page.

Out of scope: FedCM's separate `IdentityCredential`/identity-provider mediation protocol, WebOTP's dedicated SMS retrieval details, password-form autofill that does not invoke `navigator.credentials`, browser password-manager UI internals, server-side challenge verification, indirect/aliased/computed invocation forms already handled as separate syntax work, and actual authenticator or device tests. The report does not claim exhaustive coverage of all credential subtypes or browser-specific extensions.

## Exact repository source pins

All four files were fetched from live branch HEAD `c1648dd27c905ab27445cac6c62bb994062e871f`:

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | 812 lines; no Credential Management/WebAuthn token or dedicated predicate |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 1431 lines / 252 statically counted test methods; no credential-specific fixture or token |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224 lines; no credential API or passkey reference |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | 36 lines; no explicit browser credential/authenticator capability policy |

The checker’s finite `FORBIDDEN_SCRIPT` tuple includes network, persistence, worker, clipboard-read, file-read, DOM injection and related restrictions, but no `navigator.credentials`, `CredentialsContainer`, `PublicKeyCredential`, `PasswordCredential`, `OTPCredential` or `AuthenticatorResponse` predicate. The focused test module and preview contain no matching scoped identifier. `SECURITY.md` does not state whether browser-mediated credential retrieval, registration or authenticator access is allowed in the intake preview.

## Finding — credential retrieval and authenticator ceremonies are not explicitly guarded

**VERIFIED:** the pinned checker has no dedicated Credential Management/WebAuthn guard; the focused regression module has no credential-specific fixture; the current preview contains no scoped credential API use; and the security policy does not explicitly address browser credential access.

**INFERRED:** direct inline-script calls to `navigator.credentials.get()`, `create()`, `store()` or `preventSilentAccess()`, including WebAuthn `publicKey` options, are not rejected by a Credential Management-specific checker predicate. This is a static coverage gap, not evidence that the current preview can sign users in, retrieve credentials, or access an authenticator.

The W3C Credential Management specification defines `navigator.credentials` as the interface through which a page requests, creates or stores credentials. Its security discussion treats credentials as sensitive, discusses cross-domain credential access, origin confusion in framed contexts, credential leakage and the importance of user mediation. It also limits exposure to secure contexts. These browser protections reduce risk but do not establish a PocketCode policy or substitute for an explicit static preview boundary.

WebAuthn extends Credential Management with public-key registration and authentication. `create({ publicKey })` can ask a user agent/authenticator to create a credential; `get({ publicKey })` can request an assertion signed using an existing authenticator-held key. The private key is designed to remain in the authenticator, while the page receives public credential and signed-response data. WebAuthn's origin/relying-party binding and user-agent mediation are important security properties, but the resulting assertion is still sensitive authentication material that page code can process and potentially transmit through whatever egress paths are available. A secure context or authenticator prompt is not an execution sandbox.

The WebAuthn API also defines Permissions Policy controls for public-key credential creation and retrieval. Those controls are relevant deployment constraints; the inspected repository does not establish the effective headers, embedding topology or policy of any deployed origin. No assumption is made that the GitHub Pages preview currently exposes or blocks these operations.

## M227-01 — bounded regression proposal (owner-gated)

If Slice 1 is intended to exclude browser-managed credentials and authenticator interaction, consider inert source-only mutation fixtures for:
1. `navigator.credentials.get(...)` and `create(...)`;
2. `navigator.credentials.store(...)` and `preventSilentAccess()`;
3. `get({ publicKey: ... })` and `create({ publicKey: ... })` WebAuthn forms;
4. representative credential-response access, without fabricating or obtaining real credential material.

Keep the fixtures as source strings only. Do not invoke credential methods, open browser mediation UI, create a passkey, request an OTP, call an identity provider, access a hardware authenticator or send any assertion. Include positive controls for ordinary text mentioning “credentials”, unrelated form controls and the existing explicit paste workflow. Keep the rule narrow: do not forbid all uses of the word `credential` or unrelated local application identifiers.

**Owner gate:** M227-01 is a proposal only. It does not authorize checker/test edits, credential or passkey use, account sign-in, authenticator access, WebOTP/SMS retrieval, FedCM, server challenge handling, deployment Permissions Policy changes, new egress, runtime/provider/host/storage/transport/origin selection, device testing or spend.

## Evidence and limits

- **VERIFIED:** live branch HEAD; exact checker/test/preview/SECURITY blob pins; no scoped Credential Management/WebAuthn API token, checker predicate, focused fixture or preview use.
- **INFERRED:** direct scoped credential calls are outside explicit credential-specific checker coverage.
- **UNKNOWN:** actual deployed origin security context, Permissions Policy, embedding, browser mediation behavior, authenticator availability, credential-store behavior and egress reachability.
- **NOT RUN:** checker, Python tests, CI, browser, credential prompt, passkey creation/authentication, OTP, identity-provider, account or device validation.
- **UNCHANGED:** no source/test/preview/SECURITY/deployment edits; no account access, provider workload, spend or external submission.
- **OWNER GATE:** M227-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 227 result:** direct Credential Management and WebAuthn APIs are absent from the current preview but have no dedicated checker/test guard. Next: Unit 228 — refresh the live queue and inspect a genuinely separate unreviewed boundary.

## Public technical references

- W3C, [Credential Management Level 1](https://www.w3.org/TR/credential-management/) — core `CredentialsContainer` methods, credential sensitivity, origin boundaries, mediation and secure-context restrictions.
- W3C, [Credential Management Working Draft, 22 November 2026](https://www.w3.org/TR/2026/WD-credential-management-1-20261122/) — current API model and security/privacy discussion.
- MDN, [Credential Management API](https://developer.mozilla.org/en-US/docs/Web/API/Credential_Management_API) — `navigator.credentials` and supported credential families.
- MDN, [Web Authentication API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Authentication_API) — passkey registration/authentication, authenticator-held key pairs and Permissions Policy controls.
- MDN, [CredentialsContainer.get()](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/get) and [create()](https://developer.mozilla.org/en-US/docs/Web/API/CredentialsContainer/create) — request and creation method semantics.
