# Unit 501 — crypto.subtle boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `crypto.subtle`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize Web Crypto subtle operations.

`crypto.subtle` provides digest, encrypt, sign, and key-derivation methods. `crypto.getRandomValues` and `crypto.randomUUID` were absent in the same scan and are not `subtle`. The preview does not hash or encrypt the draft.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`crypto.subtle`, `crypto.getRandomValues`, and `crypto.randomUUID` were re-scanned across those bytes on 2026-12-26. All three were absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `crypto.subtle` pattern.
2. The test module has no subtle-crypto fixture. Not a test run.
3. The preview does not digest, encrypt, or sign.
4. `SECURITY.md` does not define a Web Crypto policy.

**VERIFIED:** no `crypto.subtle` guard, fixture, preview use, or SECURITY policy was found. `getRandomValues` and `randomUUID` are also absent and are not this unit.

**INFERRED:** a future `crypto.subtle.digest(...)` call is not covered by the `fetch(` ban. No claim covers `getRandomValues` as a completed unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `crypto.subtle`. A digest can fingerprint the draft. Encrypt and sign can hide or authenticate it before some other step sends it. Subtle crypto does not itself open a network connection. This preview does not transform the draft. A subtle operation is not permission to hash, encrypt, or sign it.

`crypto.subtle` stays outside Slice 1. A future proposal must separately name the algorithm and what may be passed in. Do not treat `getRandomValues` as this object.

Upstream specification and browser support were **NOT RESEARCHED**.

## M501-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `crypto.subtle`.
- Add an inert fixture that calls `crypto.subtle.digest` and does not call `getRandomValues`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `getRandomValues` or `randomUUID` unless those names are added, and do not cover indirect paths.

M501-01 does not authorize checker or test edits, cryptography, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `crypto.subtle`, `getRandomValues`, and `randomUUID` absence.
- **INFERRED:** no crypto.subtle-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, crypto, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M501-01 remains owner-gated.

**Unit 501 result:** a distinct `crypto.subtle` boundary is documented. Do not implement M501-01 without owner approval.
