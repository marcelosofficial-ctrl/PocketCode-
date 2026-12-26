# Unit 699 — IdentityCredential boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `IdentityCredential`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a federated identity credential.

`IdentityCredential` is the federated-login object the credential API can return. U676 covered `PublicKeyCredential`. U686 covered `OTPCredential`. U670 covered `navigator.credentials`. This name is the identity type. The preview does not use it.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`IdentityCredential` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `IdentityCredential` pattern.
2. The test module has no IdentityCredential fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `IdentityCredential` use.
4. `SECURITY.md` does not define a federated-identity policy.

**VERIFIED:** no `IdentityCredential` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `IdentityCredential` use is not covered by U676, U686, or U670. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `IdentityCredential`. It can start a federated sign-in and return an identity token. This preview has no account. An identity credential is not permission to sign the user in.

`IdentityCredential` stays outside Slice 1. A future proposal must keep it separate from `PublicKeyCredential` and `OTPCredential`. Do not treat U670 as this type.

Upstream specification and browser support were **NOT RESEARCHED**.

## M699-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `IdentityCredential`.
- Add an inert fixture that names `IdentityCredential` and does not name `PublicKeyCredential` or `OTPCredential`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M699-01 does not authorize checker or test edits, federated login, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `IdentityCredential` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no IdentityCredential-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, identity, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M699-01 remains owner-gated.

**Unit 699 result:** a distinct `IdentityCredential` boundary is documented. Do not implement M699-01 without owner approval.
