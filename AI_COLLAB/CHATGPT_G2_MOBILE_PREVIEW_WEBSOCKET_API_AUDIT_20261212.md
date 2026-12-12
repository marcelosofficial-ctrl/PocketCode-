# Unit 239 — WebSocket API audit

**Date:** 2026-12-12  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**Reviewed starting HEAD:** 2c6d4264148daace5703b02ee39e80abecc32940  
**Disposition:** exact-branch static checker/test/preview/security inventory plus current WHATWG, MDN, Chrome and OWASP documentation review. No WebSocket connection, handshake, server, message exchange, network observation or browser/device action was performed.

## Scope and separation

This unit covers the browser WebSocket API: the `WebSocket(url, protocols)` constructor and immediate connection attempt; URL and negotiated subprotocol/extension metadata; `CONNECTING/OPEN/CLOSING/CLOSED` state; `open`, `message`, `error` and `close` handlers/events; `send()` for text and binary payloads; `binaryType`; `bufferedAmount`; and explicit `close(code, reason)` lifecycle.

It does not re-audit U236's WebRTC peer-to-peer data channels, U237's one-way EventSource/SSE stream, U238's WebTransport reliable streams/datagrams, U196/U211 browsing-context messaging, or U188–209 navigation/resource egress. The non-standard `WebSocketStream` proposal is adjacent but not the classic `WebSocket` interface reviewed here. WebSocket is a bidirectional client/server network channel; it is not a local MessagePort and not an SSE event stream.

## Exact source pins and branch reconciliation

The active branch resolved to starting HEAD `2c6d4264148daace5703b02ee39e80abecc32940`; a compare of that SHA to the branch ref was identical (0 ahead, 0 behind). Compared with U238's audit commit `3047c76ded277ff0a59e8ffbcc702f3aa6d5af48`, the branch is five commits ahead and zero behind; the changed paths are the five continuity documents. No source drift was found in that interval.

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | 812 lines; forbidden-script tuple and inline-script scan |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 1,431 lines; 252 statically counted `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224-line static intake preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | 36-line security requirements |

All four blobs were fetched from the reviewed branch. The checker, test suite, preview and SECURITY blobs match the prior audits' pins.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` includes the word-boundary regex `\bWebSocket\b` at checker line 18. The checker extracts inline `<script>` blocks, joins their text, and applies every forbidden pattern to that inline source (lines 149–155). Therefore, a canonical direct `new WebSocket(...)` spelling in an inline script is caught by an existing lexical guard.
2. The focused test module has no `WebSocket` occurrence and no WebSocket-specific mutation fixture. Its 252 test-method count is static inventory only, not a test execution. There is no dedicated assertion for constructor rejection, `send()`, receive handlers, state observation, buffering or close lifecycle.
3. The 224-line preview contains no WebSocket reference. Its intake-only contract does not require a remote socket, live task channel, push updates or bidirectional messaging.
4. `SECURITY.md` requires outbound-network restriction, resource limits, authorization, retention controls and cleanup before public execution, but it contains no explicit WebSocket policy for handshake origins, cookies, message authorization, long-lived sessions, frame/message limits or connection teardown.
5. The token guard is lexical and limited to extracted inline scripts. It does not prove coverage for a WebSocket object supplied by another component, a computed/aliased route, a dynamically generated or external script, or calls to `send()`/message handlers that do not spell the constructor identifier. This is not evidence that any socket or network flow currently exists.

**VERIFIED:** direct-identifier guard; no WebSocket-specific fixture; no preview use; no explicit WebSocket policy in SECURITY.md; exact source pins above.  
**INFERRED:** ordinary direct identifier use inside scanned inline scripts is rejected by the current token rule. This is not API-complete coverage of socket methods or all ways to obtain a socket.

## Protocol and security implications

The WHATWG WebSockets Living Standard defines a bidirectional browser-to-server interface. Constructing a socket immediately attempts a connection; the constructor accepts a URL and optional subprotocols. The API exposes connection state and lifecycle events, receives server messages through `message`, and sends string, Blob, ArrayBuffer or ArrayBufferView data through `send()`. `bufferedAmount` reports outgoing application bytes queued but not yet transmitted; it is not a general inbound flow-control mechanism.

MDN explicitly warns that the classic WebSocket API has no backpressure. If messages arrive faster than the application processes them, buffering can exhaust device memory or CPU and make the application unresponsive. A `bufferedAmount` check can help regulate outgoing sends but does not bound incoming messages. A future implementation would need explicit inbound size/rate limits, queue bounds and cancellation/teardown.

WebSocket handshakes are not protected by ordinary CORS enforcement. Chrome's current web security guidance notes that eligible cookies can accompany handshake requests and requires explicit server-side `Origin` allowlisting to prevent Cross-Site WebSocket Hijacking. OWASP additionally recommends WSS for public endpoints, independent authentication and per-message authorization, validation of every inbound message, payload/rate/connection limits, session-expiry and logout handling, idle timeouts, and logging connection/security events without recording tokens or full sensitive message bodies. TLS protects transport confidentiality/integrity; it does not authenticate an application user, authorize a message, or make received data safe.

For Slice 1, a persistent WebSocket connection is outside the approved static intake contract. Draft source and selected-file metadata must not silently acquire a remote channel. Any future owner-approved feature would need an explicit endpoint and origin policy, authentication/session binding, message schema and authorization, bounded payload/queue/concurrency/rate behavior, reconnect policy, expiry/logout handling, privacy-safe telemetry and deterministic close on navigation/teardown. No such service or client integration is present in the reviewed preview.

## M239-01 — focused regression proposal (owner-gated)

If the intake-preview contract is intended to prohibit classic WebSocket use:
- Add an inert mutation fixture showing that `new WebSocket(...)` in an inline script is rejected by the existing guard.
- Decide whether a narrow fixture is needed for a supplied socket object's `send()`, `onmessage`/message listener, state and close lifecycle; constructor-token coverage alone does not demonstrate these methods are blocked when an object is injected.
- Add positive controls for harmless prose containing “WebSocket”, ordinary local UI event handlers and generic `addEventListener("message", ...)` usage. Do not ban generic `.send()`, message events or unrelated local abstractions.
- Keep `WebSocketStream`, aliases/computed/indirect invocation and external-script coverage explicitly scoped; do not claim this audit closes them.

Fixtures, if later authorized, should be inert source strings only. Do not open a socket, contact an endpoint, perform a handshake, send/receive messages, test CSWSH, or run a browser/device test. M239-01 is a proposal only; it does not authorize checker/test edits or runs, server/client design, endpoint selection, networking, deployment, or runtime/provider/host/storage/transport/origin decisions.

## Evidence and disposition

- **VERIFIED:** active branch HEAD and compare; exact checker/test/preview/SECURITY pins; WebSocket token guard and scan boundary; no WebSocket test fixture or preview use; no explicit WebSocket policy in SECURITY.md.
- **INFERRED:** canonical direct constructor identifier is blocked within inline scripts; object-method/lifecycle coverage remains unproven.
- **UNKNOWN:** any deployed socket server, target-wrapper support, active CSP/network policy, authentication/origin/session design, message schema, endpoint or future product need.
- **NOT RUN:** checker, Python tests, CI, browser, handshake, server, WebSocket connection, message transfer, CSWSH/security tests, network observation, device, runtime, provider or host validation.
- **UNCHANGED:** no checker/test/preview/SECURITY edits, network traffic, endpoint, provider, host, account, workload, deployment, spend, PR or Issue #1 action.
- Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED. M239-01 remains owner-gated.

## Public technical references

- WHATWG, [WebSockets Living Standard](https://websockets.spec.whatwg.org/) — API, handshake integration, state, message and close algorithms.
- MDN, [WebSockets API](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API) and [WebSocket](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket) — client/server channel, events, properties and lack of backpressure.
- MDN, [WebSocket.send()](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/send) and [bufferedAmount](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/bufferedAmount) — payloads and queued-byte semantics.
- Chrome for Developers, [Web Security guidance](https://developer.chrome.com/docs/modern-web-guidance/guides/security/security) — handshake cookies, CORS behavior and strict Origin validation.
- OWASP, [WebSocket Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/WebSocket_Security_Cheat_Sheet.html) and [WSTG WebSockets](https://wstg.org/latest/15-Client-side/09-WebSockets/) — CSWSH, auth, message validation, resource limits and testing concerns.
