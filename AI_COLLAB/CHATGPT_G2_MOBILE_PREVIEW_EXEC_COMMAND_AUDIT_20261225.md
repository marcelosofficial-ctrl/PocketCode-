# Unit 389 — document.execCommand boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `execCommand`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize editing commands.

`document.execCommand` is the legacy rich-text command surface. Commands include `insertText`, `insertHTML`, `paste`, `copy`, and `cut`. It is distinct from U272 `contenteditable`, U279 `designMode`, and U330 `clipboard.write`. The checker's `innerHTML` ban does not match `execCommand`.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`execCommand` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `execCommand` pattern. It does forbid `innerHTML`, `outerHTML`, `insertAdjacentHTML`, and `document.write`.
2. The test module has no `execCommand` fixture. Not a test run.
3. The preview changes the textarea through its `.value` in the existing clear and sample handlers. It does not call `execCommand`.
4. `SECURITY.md` does not define an editing-command policy.

**VERIFIED:** no `execCommand` guard, fixture, preview use, or SECURITY policy was found. HTML-sink bans exist and are different rules.

**INFERRED:** a future `document.execCommand("insertHTML", ...)` call is not covered by the `innerHTML` ban. A clipboard command is not covered by the `clipboard.write` audit. No claim covers indirect paths.

## Boundary and threat considerations

The relevant surface is `document.execCommand(command, showUI, value)`. `insertHTML` parses HTML into the page. `insertText` can change the focused textarea without going through the preview's own handlers. `copy` and `cut` can move the draft to the system clipboard. The command is deprecated, but a deprecated call is still a call. A browser editing command is not permission to inject HTML or to copy the draft.

`execCommand` stays outside Slice 1. A future proposal must separately name the command and whether the draft or HTML may be touched. Do not treat U272, U279, U330, or the `innerHTML` ban as this coverage.

Upstream specification and browser support were **NOT RESEARCHED**.

## M389-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `execCommand`.
- Add an inert fixture for `insertHTML` that does not assign `innerHTML`.
- Keep a positive control that the existing `.value` handlers remain allowed.
- State that lexical checks do not cover indirect paths.

M389-01 does not authorize checker or test edits, editing commands, clipboard use, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `execCommand` absence; HTML-sink bans exist.
- **INFERRED:** no execCommand-specific direct guard.
- **UNKNOWN:** current browser support for each command.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, editor, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M389-01 remains owner-gated.

**Unit 389 result:** a distinct `document.execCommand` boundary is documented. Do not implement M389-01 without owner approval.
