# Unit 505 — window.origin boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `window.origin`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize an origin read.

`window.origin` is the origin of the current document, serialized as a string. U487 covered `isSecureContext`, which is a boolean about HTTPS and similar secure contexts. This property is the origin string. `location.origin` was not this scan.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`window.origin` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `window.origin` pattern.
2. The test module has no `window.origin` fixture. Not a test run.
3. The preview does not read `window.origin`.
4. `SECURITY.md` does not define an origin-read policy.

**VERIFIED:** no `window.origin` guard, fixture, preview read, or SECURITY policy was found.

**INFERRED:** a future `window.origin` read is not covered by U487. No claim covers `location.origin`, which was not this property, or indirect paths.

## Boundary and threat considerations

The relevant surface is `window.origin`. The string identifies the scheme, host, and port. Script can compare it, put it in a message, or branch on it. Reading it does not change the origin. This preview does not need to know its origin to show a boundary and a file list. An origin read is not permission to send that string out.

`window.origin` stays outside Slice 1. A future proposal must separately name `location.origin` and `postMessage`. Do not treat U487 as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M505-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `window.origin`.
- Add an inert fixture that reads `window.origin` and does not read `isSecureContext`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `location.origin` unless that name is added, and do not cover indirect paths.

M505-01 does not authorize checker or test edits, origin reads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `window.origin` absence.
- **INFERRED:** no window.origin-specific direct guard. `location.origin` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, origin, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M505-01 remains owner-gated.

**Unit 505 result:** a distinct `window.origin` boundary is documented. Do not implement M505-01 without owner approval.
