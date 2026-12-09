# Unit 196 — mobile preview cross-context messaging egress audit

**Status:** DONE — exact-head static source/test inventory only  
**Date:** 2026-12-09  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `1426b88fe26f092ffb434f7eb414c7b1cc082a98`

## Scope and prior-work separation

This audit checks whether inline JavaScript in the mobile intake preview can transmit draft or selected-file data to another browsing context through browser messaging APIs. It is distinct from U188 script navigation, U189 form submission, U190 declarative navigation, U191 external resource loading, U194 filesystem writes, and U195 native OS Web Share. It does not assert that the preview is currently embedded or opened by another window.

## Exact source/test pins

| File | Blob SHA |
|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` |

The branch was verified at `1426b88`. The audit source pins are unchanged from the immediately preceding exact-head review; comparing `facabad9a738501eeb92646c767052bb8dcaf090` to current HEAD shows only the Unit 195 audit and continuity-document commits, with no checker, test, preview or security-policy changes. The focused test file contains 252 statically counted `test_*` methods.

## Verified source facts

1. The checker's `FORBIDDEN_SCRIPT` tuple blocks several network, persistence, worker, dynamic-code, file-read and clipboard-read APIs, but contains no `postMessage`, `MessageChannel`, `BroadcastChannel`, `window.parent` or `window.opener` pattern.
2. The focused test file contains no cross-context messaging references or mutation fixtures.
3. The pinned preview HTML contains no cross-context messaging API references. Its current script edits the page-local draft and metadata inventory and copies only the fixed illustrative sample.
4. `SECURITY.md` requires outbound-network restriction for a future execution service and disclaims certification; it does not explicitly specify a browser-preview cross-context messaging rule.

## Finding — cross-context message transfer is outside the current checker patterns

**INFERRED checker gap:** a future or injected inline-script mutation such as `window.parent.postMessage({source: editor.value}, "*")` or `window.opener.postMessage({files: Array.from(picker.files)}, "*")` is not matched by the current forbidden-script patterns. A `MessagePort.postMessage()` or `BroadcastChannel.postMessage()` call can likewise transfer structured-cloneable values, including strings and File objects, to another context/channel. Unlike Web Share, these message sends do not require a user to choose a share target. Whether a recipient exists or can access the message depends on the actual browsing-context topology and origin/channel setup, which this static audit does not establish.

The current preview contains no such calls. This is a checker coverage gap for future/injected mutations, not evidence of present data transfer, a live opener/parent, or an exploitable deployment.

## Bounded regression proposal

**M196-01 — owner-gated only:** add focused inline-script mutation fixtures for:
- `window.parent.postMessage({source: editor.value}, "*")`;
- `window.opener.postMessage({files: Array.from(picker.files)}, "*")`;
- a generic `port.postMessage({source: editor.value})` (or BroadcastChannel instance send).

Each mutation should produce a forbidden cross-context messaging error while the unmodified preview remains accepted. A narrow `postMessage(` invocation guard would cover the common direct call surface without rejecting mere capability/port construction; document that aliases, computed property access and nonstandard bridges are outside the static pattern's proof. Do not change the existing fixed-sample clipboard behavior or claim exhaustive browser isolation.

## Evidence classification and boundaries

- **VERIFIED:** current branch/HEAD; exact checker/test/preview/security blob pins; checker-pattern inventory; 252 static test-method count; absence of messaging references in the current preview and focused test file.
- **INFERRED:** direct `postMessage(` mutation forms are not matched by the inspected checker.
- **NOT RUN:** checker, Python tests, CI, browser, cross-window/channel, accessibility, device, runtime, provider, storage or host validation.
- **UNCHANGED:** no source, test, preview, security, runtime, provider, storage, transport, origin or host edits; no owner decision, G2 implementation authorization, spend or external action.
- Issue #1 remains OPEN with seven unchecked acceptance criteria; WP-09 remains BLOCKED.

**Unit 196 result:** completed a distinct static-checker audit of cross-context message egress. M196-01 is a bounded, owner-gated regression proposal. Next: Unit 197, refresh the live queue and continue exact-head inventory without duplicating M135–M196.
