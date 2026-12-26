# Unit 507 — crypto.getRandomValues boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `crypto.getRandomValues`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a random-byte fill.

`crypto.getRandomValues(array)` writes cryptographically strong random bytes into a typed array. U501 covered `crypto.subtle`, which hashes, encrypts, and signs. This method only fills random bytes. `crypto.randomUUID` was absent in the same scan and is not this method.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`crypto.getRandomValues` and `crypto.randomUUID` were re-scanned across those bytes on 2026-12-26. Both were absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getRandomValues` pattern.
2. The test module has no getRandomValues fixture. Not a test run.
3. The preview does not fill a random buffer.
4. `SECURITY.md` does not define a random-bytes policy.

**VERIFIED:** no `getRandomValues` guard, fixture, preview call, or SECURITY policy was found. `randomUUID` is also absent and is not this unit.

**INFERRED:** a future `crypto.getRandomValues` call is not covered by U501. No claim covers `Math.random`, which was not this method, or indirect paths.

## Boundary and threat considerations

The relevant surface is `getRandomValues`. The bytes can be a token, a filename, or a key that another step then stores or sends. The call itself does not leave the page. This preview does not mint secrets. Random bytes are not permission to create a hidden identifier for the draft.

`getRandomValues` stays outside Slice 1. A future proposal must separately name `randomUUID` and what the bytes may be used for. Do not treat U501 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M507-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getRandomValues`.
- Add an inert fixture that calls `crypto.getRandomValues` and does not call `crypto.subtle` or `randomUUID`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `Math.random` or `randomUUID` unless those names are added, and do not cover indirect paths.

M507-01 does not authorize checker or test edits, random generation, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getRandomValues` and `randomUUID` absence.
- **INFERRED:** no getRandomValues-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, crypto, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M507-01 remains owner-gated.

**Unit 507 result:** a distinct `crypto.getRandomValues` boundary is documented. Do not implement M507-01 without owner approval.
