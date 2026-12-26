# Unit 727 — getRandomValues boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use `crypto.getRandomValues`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize random-value generation.

`crypto.getRandomValues(typedArray)` fills a typed array with cryptographically strong random values. It is distinct from U725 `crypto.subtle`. The preview does not generate random values.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`crypto.getRandomValues` was re-checked against these unchanged pins on 2026-12-26. The re-read `FORBIDDEN_SCRIPT` does not name it.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `getRandomValues` pattern.
2. The test module has no getRandomValues fixture. Not a test run.
3. The preview pin is unchanged from the scan that found no `getRandomValues` use.
4. `SECURITY.md` does not define a getRandomValues policy.

**VERIFIED:** no `getRandomValues` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `crypto.getRandomValues(...)` call is not covered by U725. No claim covers other crypto methods as this unit, or indirect paths.

## Boundary and threat considerations

The relevant surface is `crypto.getRandomValues`. Script can generate random bytes that could later be used as keys, nonces, or identifiers. This preview does not generate random values. Generating random values is not permission to use them as cryptographic material or as identifiers for the draft.

`crypto.getRandomValues` stays outside Slice 1. A future proposal must keep it separate from `crypto.subtle`. Do not treat U725 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M727-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `getRandomValues`.
- Add an inert fixture that calls `crypto.getRandomValues` and does not use the result as a key or an identifier.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover other crypto methods unless those names are added, and do not cover indirect paths.

M727-01 does not authorize checker or test edits, random-value generation, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `getRandomValues` absence from `FORBIDDEN_SCRIPT`.
- **INFERRED:** no getRandomValues-specific direct guard. Other crypto methods were not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, random, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M727-01 remains owner-gated.

**Unit 727 result:** a distinct `getRandomValues` boundary is documented. Do not implement M727-01 without owner approval.
