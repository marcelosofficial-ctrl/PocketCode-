# Unit 524 — document.readyState boundary audit

Date: 2026-12-26  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not read `document.readyState`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a ready-state read.

`document.readyState` is `loading`, `interactive`, or `complete`. The preview's script runs from the page as written. It does not branch on this property. `DOMContentLoaded` was not this property.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.readyState` was re-scanned across those bytes on 2026-12-26.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `readyState` pattern. A bare search for the word was not used beyond the scanned token `document.readyState` and `readyState`.
2. The test module has no readyState fixture. Not a test run.
3. The preview does not read `document.readyState`.
4. `SECURITY.md` does not define a ready-state policy.

**VERIFIED:** no `readyState` guard, fixture, preview read, or SECURITY policy was found for this token.

**INFERRED:** a future `document.readyState` read is not covered by the current script-order checks. No claim covers `readystatechange`, which was not this property, or indirect paths.

## Boundary and threat considerations

The relevant surface is `document.readyState`. Script can wait until `complete` and then act, including after other resources load. This preview does not wait on that flag. A ready-state read is not permission to defer work until the document says it is complete.

`document.readyState` stays outside Slice 1. A future proposal must separately name `readystatechange`. Do not treat the current script placement as this property.

Upstream specification and browser support were **NOT RESEARCHED**.

## M524-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `document.readyState`.
- Add an inert fixture that reads `document.readyState` and does not listen for `readystatechange`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `readystatechange` unless that name is added, and do not cover indirect paths.

M524-01 does not authorize checker or test edits, ready-state reads, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `readyState` absence.
- **INFERRED:** no readyState-specific direct guard. `readystatechange` was not this unit.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, load, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M524-01 remains owner-gated.

**Unit 524 result:** a distinct `document.readyState` boundary is documented. Do not implement M524-01 without owner approval.
