# Unit 473 — credentials.get boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `credentials.get`. `navigator.credentials`, `credentials.get`, and `credentials.create` are absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize the Credential Management API.

`navigator.credentials.get()` can request a stored password or a passkey. `credentials.create` makes a new credential. Neither is the file input, and neither is `localStorage`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`navigator.credentials`, `credentials.get`, and `credentials.create` were re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `credentials.get` or `credentials.create` pattern.
2. The test module has no credential fixture. Not a test run.
3. The preview does not request or create a credential.
4. `SECURITY.md` does not define a credential-management policy.

**VERIFIED:** no credential-management guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `navigator.credentials.get()` call is not covered by the `localStorage` ban or by the file-input checks. No claim covers a password field by itself, which was not this method, or indirect paths.

## Boundary and threat considerations

The relevant surface is `credentials.get` and `credentials.create`. A successful get can return an account secret or an assertion. The preview has no account and no login. Asking for a credential is not permission to identify the user or to store a password.

`credentials.get` stays outside Slice 1. A future proposal must separately name the credential type and what may be returned. Do not treat the file picker as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M473-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `credentials.get` and `credentials.create`.
- Add an inert fixture that calls `navigator.credentials.get` and does not use the file input.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M473-01 does not authorize checker or test edits, credentials, accounts, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `navigator.credentials`, `credentials.get`, and `credentials.create` absence.
- **INFERRED:** no credential-management-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, credentials, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M473-01 remains owner-gated.

**Unit 473 result:** a distinct `credentials.get` boundary is documented. Do not implement M473-01 without owner approval.
