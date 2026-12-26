# Unit 413 — document.open boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `document.open`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize opening a document write stream.

`document.open()` clears the current document and starts a write stream. `document.write` and `document.close` finish it. The checker already forbids `document.write(`. It does not name `document.open`. `document.close` was also absent in this scan and is noted here only as absent, not as its own unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`document.open` and `document.close` were re-scanned across those bytes on 2026-12-25. The checker line that forbids script contains the pattern `document\.write`. That was read from the forbidden-script list, not from a test run.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `document.open` pattern. It does forbid `document.write(`.
2. The test module has no `document.open` fixture. Not a test run.
3. The preview does not open a document stream. It never replaces the whole document from script.
4. `SECURITY.md` does not define a `document.open` policy.

**VERIFIED:** no `document.open` guard, fixture, preview use, or SECURITY policy was found. The `document.write` ban is a different rule. `document.close` is also absent and is not this unit's ban.

**INFERRED:** a future `document.open()` call that does not also spell `document.write` is not covered by the write ban. A call that then writes can still trip the write ban. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `document.open()`, which throws away the current document, including the textarea, the file list, and the boundary text. A following write can install a different page. The write ban catches the `document.write` spelling. It does not catch `open` alone. Opening the stream is already a destructive navigation of this document. A document stream is not permission to replace the preview.

`document.open` stays outside Slice 1. A future proposal must separately name why the existing document would be cleared. Do not treat the `document.write` ban as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M413-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `document.open` that does not depend on `document.write`.
- Add an inert fixture that calls `document.open()` and does not call `document.write`.
- Keep the existing `document.write` ban. Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `document.close` unless that name is added, and do not cover indirect paths.

M413-01 does not authorize checker or test edits, document streams, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `document.open` absence; `document.write(` ban exists; `document.close` absence.
- **INFERRED:** no document.open-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, document stream, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M413-01 remains owner-gated.

**Unit 413 result:** a distinct `document.open` boundary is documented. Do not implement M413-01 without owner approval.
