# Unit 393 — history traversal boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not traverse session history. `history.back`, `history.go`, and `history.forward` are absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize history traversal.

These methods move the current tab to another entry in its session history. That is distinct from U294 `history.pushState`, which writes an entry, and from U345 `history.length`, which only reads the count. `location.reload` and `location.replace` were absent in the same scan and are not this unit.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`history.back`, `history.go`, and `history.forward` were re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `history.back`, `history.go`, or `history.forward` pattern.
2. The test module has no traversal fixture. Not a test run.
3. The preview does not call these methods. It has no scripted navigation.
4. `SECURITY.md` does not define a session-history traversal policy.

**VERIFIED:** no history-traversal guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `history.back()` or `history.go(-1)` call in inline script is not covered by the `pushState` audit or the `history.length` audit. No claim covers `location.reload` or `location.replace`, which remain separate candidates, or indirect paths.

## Boundary and threat considerations

The relevant surface is `history.back()`, `history.forward()`, and `history.go(delta)`. Any of them can leave this document and show a previous one, or return to it. The draft lives in the textarea of this document. Traversal does not by itself upload that draft. It can still discard the visible page, or reveal a prior same-tab document, without a user-activated link. A browser back stack is not an application navigation feature for this preview.

History traversal stays outside Slice 1. A future proposal must separately name the delta and whether leaving the page is acceptable. Do not treat U294 or U345 as this coverage.

Upstream specification and browser support were **NOT RESEARCHED**.

## M393-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider forbidden patterns for `history.back`, `history.forward`, and `history.go`.
- Add an inert fixture for `history.go(-1)` that does not call `pushState`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover `location.reload` unless that unit is added, and do not cover indirect paths.

M393-01 does not authorize checker or test edits, history traversal, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `history.back`, `history.go`, and `history.forward` absence.
- **INFERRED:** no traversal-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, history, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M393-01 remains owner-gated.

**Unit 393 result:** a distinct session-history traversal boundary is documented. Do not implement M393-01 without owner approval.
