# Unit 516 — crypto.randomUUID boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `crypto.randomUUID`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a random UUID.

`crypto.randomUUID()` returns a new UUID string. U507 covered `crypto.getRandomValues`, which fills a byte array. U501 covered `crypto.subtle`. This method returns one identifier string.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`crypto.randomUUID` was re-scanned across those bytes on 2026-12-26. U515 was not issued.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `randomUUID` pattern.
2. The test module has no randomUUID fixture. Not a test run.
3. The preview does not mint a UUID.
4. `SECURITY.md` does not define a UUID policy.

**VERIFIED:** no `randomUUID` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `crypto.randomUUID()` call is not covered by U507. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `randomUUID`. The string can label the draft, a file row, or a later request. It does not leave the page by itself. This preview does not assign hidden ids. A UUID is not permission to tag the draft.

`randomUUID` stays outside Slice 1. A future proposal must separately name where the string may be stored or sent. Do not treat U507 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M516-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `randomUUID`.
- Add an inert fixture that calls `crypto.randomUUID` and does not call `getRandomValues`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover indirect paths.

M516-01 does not authorize checker or test edits, UUID generation, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `randomUUID` absence.
- **INFERRED:** no randomUUID-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, crypto, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M516-01 remains owner-gated.

**Unit 516 result:** a distinct `crypto.randomUUID` boundary is documented. Do not implement M516-01 without owner approval.
