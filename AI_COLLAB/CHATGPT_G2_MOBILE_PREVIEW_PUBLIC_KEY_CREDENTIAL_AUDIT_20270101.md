# Unit 1101 — PublicKeyCredential boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use PublicKeyCredential. `PublicKeyCredential` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize WebAuthn.

`PublicKeyCredential` is the object for WebAuthn. It lets script create or use a passkey. That can perform strong authentication after static checks have passed. It is distinct from ordinary password fields.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `PublicKeyCredential` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `PublicKeyCredential` pattern. The checker bans certain dynamic APIs. Those checks read the file text. They do not watch WebAuthn calls made later.
2. The test module has no PublicKeyCredential fixture. Not a test run.
3. The preview script does not use `PublicKeyCredential`.
4. `SECURITY.md` does not define a WebAuthn policy.

**VERIFIED:** no `PublicKeyCredential` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new PublicKeyCredential(...)` or credentials call in inline script is not covered by a PublicKeyCredential prohibition. The existing bans can still fail if those names appear. No claim covers ordinary password fields.

## Boundary and threat considerations

The relevant surface is `credentials.create` with a public-key option. A script can register or use a passkey. The preview's safety argument depends on no WebAuthn beyond the current page.

PublicKeyCredential stays outside Slice 1. A future proposal must separately name which WebAuthn operations may be used and how the no-WebAuthn boundary remains in force. Do not treat ordinary password fields as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1101-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `PublicKeyCredential`.
- Add an inert fixture that checks for `PublicKeyCredential` without using it.
- Keep a positive control that the existing password fields remain allowed.
- State that lexical checks do not cover ordinary password fields.

M1101-01 does not authorize checker or test edits, WebAuthn, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `PublicKeyCredential` absence.
- **INFERRED:** no PublicKeyCredential-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, WebAuthn, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1101-01 remains owner-gated.

**Unit 1101 result:** a distinct `PublicKeyCredential` boundary is documented. Do not implement M1101-01 without owner approval.
