# Unit 209 — mobile-preview alternate clipboard-write surface audit

**Date:** 2026-12-10  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed branch HEAD:** `d21960dcae8dea28c5a1ad773fde53d39cc29c4f`  
**Disposition:** exact-head static source/test inventory only. No checker/test edits, test execution, CI, browser, device or external actions.

## Scope and prior-work separation

This pass checks alternate browser clipboard-write mechanisms that could bypass the preview's deliberately narrow fixed-sample copy interaction. It is distinct from U195 Web Share, U196 cross-context messaging, U197–198 computed/aliased forbidden API invocation, and U207 indirect invocation of blocked APIs. It does not revisit clipboard reads.

Clipboard writes are a local device-side disclosure surface, not by themselves network egress. A script that copies draft content can place it on the user's clipboard; subsequent disclosure depends on user or platform behavior. This audit does not claim silent network transmission.

## Exact source pins

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | FORBIDDEN_SCRIPT and clipboard/copy invariants |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 252 statically counted test methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | clipboard usage and sample fallback |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | outbound-network policy |

The branch HEAD was refreshed to `d21960dcae8dea28c5a1ad773fde53d39cc29c4f`. These source pins are unchanged from U207. The focused test file contains 252 statically counted `test_*` methods.

## Verified observations

1. The checker explicitly requires `navigator.clipboard.writeText(sample.value)` in the named Copy handler, waits for completion before announcing success, and requires a manual select-text fallback. It rejects direct draft reads in the existing allowed writeText path through dedicated source-reader assertions/tests.
2. `FORBIDDEN_SCRIPT` blocks clipboard `read()`/`readText()`, but contains no explicit `navigator.clipboard.write(` or `document.execCommand(` guard.
3. The checker source contains no `execCommand` rule. The focused tests contain no `execCommand` or `navigator.clipboard.write(` fixture. Existing tests cover misuse of the allowed `writeText` path, not these alternate write mechanisms.
4. The current preview uses only `navigator.clipboard.writeText(sample.value)` in its explicit Copy action and `sample.focus()/sample.select()` for manual fallback. It contains no `navigator.clipboard.write(` or `document.execCommand` call.
5. `SECURITY.md` requires default outbound-network restriction; it does not define a browser-preview clipboard-write allowlist.

## Finding — alternate clipboard writes are not explicitly guarded

**VERIFIED:** the checker has an explicit fixed-sample `writeText` requirement and clipboard-read prohibition, but no explicit rule naming `navigator.clipboard.write()` or legacy `document.execCommand("copy")`.

**INFERRED:** an inline-script mutation that introduces one of these alternate write APIs is outside the clipboard-specific checks identified above. `navigator.clipboard.write()` can write ClipboardItem payloads; `execCommand("copy")` can copy the current selection. Depending on surrounding code and other structural assertions, a particular mutation may trigger unrelated checks; this audit does not claim every possible source-read/copy sequence evades every checker predicate.

The current preview does not use either API. This is a bounded checker-coverage observation, not evidence that current preview data is copied or disclosed.

## M209-01 — bounded regression proposal (owner-gated)

If the owner intends the fixed-sample Copy action to be the only programmatic clipboard-write path, consider inert mutation fixtures for:
- `navigator.clipboard.write([new ClipboardItem(...)])`;
- `document.execCommand("copy")` in inline script.

Assert rejection without invoking either browser API. Keep the unmodified preview and its fixed-sample `writeText(sample.value)` path as positive controls. Do not reject the documented manual selection fallback merely because it calls `sample.select()`. Avoid broad bans on unrelated `execCommand` strings if a narrow executable-call rule suffices. Keep clipboard-write policy distinct from network-egress claims.

**Owner gate:** M208-01 is a proposal only. It does not authorize checker/test edits, broaden Slice 1, or select runtime/provider/host/storage/transport/origin. No external action is implied.

## Evidence and limits

- **VERIFIED:** refreshed branch HEAD; exact source pins; checker clipboard-specific rules; 252 test-method count; absence of alternate write APIs in checker/tests/current preview; current fixed-sample copy path.
- **INFERRED:** alternate clipboard-write calls are not explicitly covered by the current clipboard-specific checker rules.
- **NOT RUN:** checker, Python tests, CI, browser clipboard behavior, device, network, accessibility, runtime, provider or host validation.
- **UNCHANGED:** no source/test/preview/SECURITY changes; no owner decision, G2 implementation, spend, account, provider workload, deployment or external submission.
- **GATE:** M208-01 remains owner-gated; G2 implementation unauthorized. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 209 result:** alternate clipboard-write mechanisms are documented as a distinct local disclosure boundary. Next: Unit 210 — refresh the live queue and inspect a genuinely separate, unreviewed boundary.
