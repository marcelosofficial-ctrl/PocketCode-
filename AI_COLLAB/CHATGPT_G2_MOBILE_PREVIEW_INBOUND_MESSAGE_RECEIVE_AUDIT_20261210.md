# Unit 211 — mobile-preview inbound cross-context message-receive audit

**Date:** 2026-12-10  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed branch HEAD:** `1d9e46620caa0fbef0bddc08409e8bd29c4e539a`  
**Disposition:** exact-head static source/test inventory only. No checker/test edits, test execution, CI, browser, device or external actions.

## Scope and separation

This pass examines *receiving* messages from another browsing context or message endpoint in the intake preview. It is distinct from U196's outbound `postMessage()`/MessagePort messaging, U197–198 invocation-shape bypasses, U207 indirect API invocation, and U210 geolocation access. It does not assume the preview is embedded, has an opener, or has an established cross-context protocol.

Inbound messages are untrusted input. A future listener could consume data from a parent/opener window, MessagePort, or BroadcastChannel; whether a sender exists, what origin it has, and whether a receiver validates source/origin are deployment- and protocol-dependent. This audit does not claim current message receipt, code execution, or exploitable behavior.

## Exact source pins

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | `FORBIDDEN_SCRIPT`, inline-script extraction and event/API guards |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 252 statically counted `test_*` methods; message-listener fixture search |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | inline event listeners and cross-context receive APIs |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | stated network/isolation requirements |

## Verified observations

1. The checker scans inline script bodies against a finite `FORBIDDEN_SCRIPT` tuple (lines 17–26; applied at line 153). It has no rule for `addEventListener("message")`, `onmessage`, MessagePort message reception, or `BroadcastChannel.onmessage`.
2. The focused suite contains 252 statically counted test methods and no message-receive or `onmessage` mutation fixture. Its existing event-related fixtures concern the local file-drop guard and local UI lifecycle.
3. The current preview has no `message` event listener, `onmessage` assignment, MessagePort/BroadcastChannel receiver, or inbound cross-context protocol. Its event listeners are local UI interactions (pointer/focus/key/click/change/cancel/input).
4. `SECURITY.md` describes outbound-network restriction and future execution isolation; it does not define an inbound browser-preview messaging policy.
5. U196's documented scope is outbound message transfer. Its proposed send-side fixtures do not establish a receive-side guard. U210 independently audited geolocation access.

## Finding — inbound message handlers are not explicitly guarded

**VERIFIED:** the inspected checker has no dedicated inbound message-event or handler-property rule; the focused tests have no receive-side fixture; the current preview has no such listener.

**INFERRED:** a future inline-script mutation such as `window.addEventListener("message", handler)`, `window.onmessage = handler`, `port.addEventListener("message", handler)`, or `channel.onmessage = handler` is not covered by a message-receive-specific prohibition. Such a handler can accept structured-cloneable data from another context/channel. A particular mutation may still trip unrelated checker assertions; this audit does not claim universal bypass of every predicate or prove a sender can reach the page.

This is a distinct inbound trust-boundary observation, not network egress and not evidence of current preview behavior.

## M211-01 — bounded regression proposal (owner-gated)

If the static intake preview is intended to have no cross-context input channel, consider inert source-mutation fixtures for:

- `window.addEventListener("message", ...)`;
- `window.onmessage = ...`;
- `port.addEventListener("message", ...)` or `port.onmessage = ...`;
- `channel.onmessage = ...` for a BroadcastChannel receiver.

Assert checker rejection without constructing channels, dispatching events, opening windows, or sending/receiving messages. Keep the unmodified preview and an unrelated local UI event (for example, a `click` listener) as positive controls. Do not reject all event listeners indiscriminately. If a future owner-approved integration needs inbound messages, require a separately specified protocol with explicit sender/source/origin validation and bounded message schemas; this audit does not authorize that integration.

**Owner gate:** M211-01 is a proposal only. It does not authorize checker/test edits, broaden Slice 1, or select a runtime/provider/host/storage/transport/origin. No external action is implied.

## Evidence and limits

- **VERIFIED:** branch HEAD; exact checker/test/preview/SECURITY blob pins; absence of a receive-specific checker rule and receive fixtures/use; 252 static test-method count; U196 send/receive scope distinction.
- **INFERRED:** the listed inbound handler forms are not covered by a dedicated message-receive prohibition and could accept cross-context input if a sender/channel is present.
- **UNKNOWN:** actual embedding, opener/parent topology, channel reachability, sender origins and any future message protocol.
- **NOT RUN:** checker, Python tests, CI, browser, message delivery, origin validation, accessibility, device, runtime, provider or host validation.
- **UNCHANGED:** no source/test/preview/SECURITY changes; no owner decision, G2 implementation, spend, account, provider workload, deployment or external submission.
- **OWNER GATE:** M211-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 211 result:** a distinct inbound cross-context message-receive boundary is documented. Next: Unit 212 — refresh the live queue and inspect a genuinely separate, unreviewed boundary.
