# Unit 421 — document.close boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `document.close`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize document stream closing.

`document.close()` finishes a document opened with `document.open` and `document.write`. It is the counterpart to U413 `document.open`. The checker's `document.write` ban does not match the spelling `document.close`. Distinct from any prior location units.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.close` was re-scanned across those bytes on 2026-12-25. Absent. The checker forbids `document.write`.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `document.close` pattern. It does forbid `document.write`.
2. The test module has no document.close fixture. Not a test run.
3. The preview does not open or close a document stream. Filenames use `textContent`.
4. `SECURITY.md` does not define a document.close policy.

**VERIFIED:** no document.close guard, fixture, preview use, or SECURITY policy was found. The `document.write` ban exists and does not spell `close`.

**INFERRED:** a future `document.close()` call in inline script is not covered by the `document.write` ban. No claim covers the open/write/close sequence as a whole.

## Boundary and threat considerations

The relevant surface is closing a document writing stream. The preview's boundary text and controls are static nodes. A scripted close is part of the classic document-stream API that the intake design does not require, and it is not named by the existing write ban.

document.close stays outside Slice 1. A future proposal must separately name why closing a document stream would be required. Do not treat the `document.write` ban or U413 as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M421-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `document.close` that does not rely on the `document.write` spelling.
- Add an inert fixture that calls `close()` and does not call `write`.
- Keep the existing `document.write` ban. Keep a positive control that `textContent` filename rendering remains allowed.
- State that lexical checks do not cover the full open/write/close sequence unless those units are considered together.

M421-01 does not authorize checker or test edits, document streams, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `document.close` absence; `document.write` ban exists and does not contain this name.
- **INFERRED:** no document.close-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M421-01 remains owner-gated.

**Unit 421 result:** a distinct `document.close` boundary is documented. Do not implement M421-01 without owner approval.
