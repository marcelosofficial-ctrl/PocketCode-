# Unit 670 — navigator.credentials boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `navigator.credentials`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize the Credential Management API.

`navigator.credentials.get()` and `navigator.credentials.create()` can request a password, a passkey, or a federated credential. U649 covered `permissions.query`, which only asks a permission state. The preview does not use `navigator.credentials`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.credentials` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `navigator.credentials` pattern.
2. The test module has no credentials fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `navigator.credentials` use.
4. `SECURITY.md` does not define a credential policy.

**VERIFIED:** no `navigator.credentials` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `navigator.credentials.get` call is not covered by U649. No claim covers `PublicKeyCredential` as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `navigator.credentials`. A prompt can return a stored login or a passkey. This preview has no account. Credential management is not permission to ask for a login.

`navigator.credentials` stays outside Slice 1. A future proposal must separately name `PublicKeyCredential`. Do not treat U649 as this object.

Upstream specification and browser support were **NOT RESEARCHED**.

## M670-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `navigator.credentials`.
- Add an inert fixture that calls `navigator.credentials.get` and does not call `permissions.query`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `PublicKeyCredential` unless that name is added, and do not cover indirect paths.

M670-01 does not authorize checker or test edits, credentials, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.credentials` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no navigator.credentials-specific direct guard. `PublicKeyCredential` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, credentials, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M670-01 remains owner-gated.

**Unit 670 result:** a distinct `navigator.credentials` boundary is documented. Do not implement M670-01 without owner approval.
