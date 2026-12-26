# Unit 460 — postMessage boundary audit

Date: 2026-12-25  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not call `postMessage`. That identifier is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize a cross-window or cross-port message.

`postMessage` sends a structured clone to another window, a frame, or a message port. U353 covered `window.opener`. U281 covered `window.open`. Neither is this method. The `fetch(` ban does not match `postMessage`. Numbers U454–U459 were left unused here because the previous handoff had already queued other names.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

`postMessage` was re-scanned across those bytes on 2026-12-25.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `postMessage` pattern. It does forbid `\bfetch\s*\(` and `indexedDB`.
2. The test module has no `postMessage` fixture. Not a test run.
3. The preview does not post a message. It does not listen for `message` either. The `message` event name was not this scan.
4. `SECURITY.md` does not define a postMessage policy.

**VERIFIED:** no `postMessage` guard, fixture, preview call, or SECURITY policy was found.

**INFERRED:** a future `target.postMessage(data, origin)` call is not covered by the `fetch(` ban or by U353. No claim covers a `message` listener, which was not this method, or indirect paths.

## Boundary and threat considerations

The relevant surface is `postMessage(message, targetOrigin, transfer)`. The message can carry the draft. `targetOrigin` of `*` accepts any receiver. A transferred port keeps the channel open. This preview has one document and does not talk to another window. A message port is not permission to send the draft off the page.

`postMessage` stays outside Slice 1. A future proposal must separately name the target, the origin check, and what may be cloned. Do not treat U353 or the fetch ban as this method.

Upstream specification and browser support were **NOT RESEARCHED**.

## M460-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `postMessage`.
- Add an inert fixture that calls `postMessage` with a specific origin and does not call `fetch(`.
- Keep a positive control that the current preview remains allowed.
- State that lexical checks do not cover a `message` event listener unless that unit is added, and do not cover indirect paths.

M460-01 does not authorize checker or test edits, cross-window messaging, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `postMessage` absence; `indexedDB` ban exists and is a different rule.
- **INFERRED:** no postMessage-specific direct guard.
- **UNKNOWN:** any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, messaging, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M460-01 remains owner-gated.

**Unit 460 result:** a distinct `postMessage` boundary is documented. Do not implement M460-01 without owner approval.
