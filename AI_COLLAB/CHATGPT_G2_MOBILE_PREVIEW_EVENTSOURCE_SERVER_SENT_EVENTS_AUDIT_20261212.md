# Unit 237 — EventSource / Server-Sent Events audit

**Date:** 2026-12-12  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**Reviewed starting HEAD:** 2d1944fb84a09187063b0501d264d1b595b08381  
**Disposition:** exact-branch static checker/test/preview/security inventory plus current WHATWG HTML, MDN and OWASP review. No EventSource connection, stream request, credentials, server, network transfer or browser/device action was created.

## Scope and separation

This unit covers the native EventSource API and its server-sent event (SSE) connection lifecycle: constructor and URL, optional `withCredentials`, `CONNECTING/OPEN/CLOSED` state, `open/message/error` handlers, custom event listeners, automatic reconnection, `Last-Event-ID` replay cursor and explicit `close()`.

SSE is a one-way server-to-browser stream over HTTP, distinct from U236's bidirectional WebRTC peer data channels, WebSocket's bidirectional protocol, U196/U211 local or browsing-context messaging, U231 Push subscriptions/notifications, and U188–209 navigation, resource and other egress routes. The WHATWG EventSource API is also distinct from application code that implements SSE over `fetch()` and ReadableStream; this audit does not claim those alternate routes are closed. Alias/computed/indirect invocation remains bounded by the separate prior audits, not proven complete here.

## Exact source pins and branch reconciliation

The active branch ref resolved to starting HEAD `2d1944fb84a09187063b0501d264d1b595b08381`. Latest five commits: `2d1944f` (U236 checkpoint), `9ea2332` (U236 index), `ce610c6` (U236 state), `d68ab4c` (U236 queue), `c80b603` (U237 queue).

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | 812 lines; forbidden-script tuple and inline-script scan |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 1,431 lines; 252 statically counted `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224-line static intake preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | 36-line security requirements |

All four files were fetched from the reviewed branch head. The focused test module and preview contain no EventSource/SSE-specific token or fixture.

## Verified repository observations

1. The checker's `FORBIDDEN_SCRIPT` tuple includes the word-boundary EventSource identifier pattern at line 19. At lines 149–155, it extracts inline script blocks and applies each forbidden pattern to their joined source. A canonical direct `EventSource` identifier in an inline script is therefore rejected by an existing broad rule.
2. The test module has no occurrence of `EventSource`, `text/event-stream`, SSE, `Last-Event-ID` or the scoped lifecycle identifiers. Existing generic network tests do not independently pin the EventSource rule with a focused mutation regression. The static count of 252 test methods is an inventory count, not a test run.
3. The 224-line preview contains no EventSource/SSE reference. Its existing intake-only posture does not require server push, progress streaming or live remote updates.
4. `SECURITY.md` requires outbound-network restriction, resource limits and cleanup before future public execution, but has no explicit SSE/EventSource rule or stream-specific authentication, replay, cross-origin and long-lived-connection policy.
5. The guard is lexical and limited to extracted inline scripts. It does not prove API-complete coverage for aliases, computed properties, objects supplied by another component, external scripts, or a future `fetch()`-based SSE implementation. The report does not claim that any SSE connection or data flow exists today.

**VERIFIED:** the broad direct-identifier token guard; absence of a focused EventSource fixture; absence of EventSource in the preview; and absence of an explicit SSE policy in SECURITY.md.

**INFERRED:** ordinary direct EventSource identifier use in inline script is caught by the existing token rule. That finding does not establish coverage of every construction or streaming transport path.

## Protocol and security implications

The [WHATWG HTML Living Standard](https://html.spec.whatwg.org/multipage/server-sent-events.html) defines EventSource as a Window/Worker interface. It opens a URL-backed HTTP event stream, delivers default `message` and named events, tracks connection state, reconnects after eligible failures, sends `Last-Event-ID` on reconnection when present, and aborts the fetch on `close()`. The standard allows a server to stop reconnection with HTTP 204. The `withCredentials` option defaults to false; true selects credentialed requests. This is not a general-purpose client-to-server send channel.

[MDN's EventSource reference](https://developer.mozilla.org/en-US/docs/Web/API/EventSource) documents the constructor, connection state, credentials flag, handlers and close method. [OWASP WSTG-CLNT-20](https://wstg.owasp.org/latest/15-Client-side/20-Server-Sent_Events/) highlights stream-specific risks: credential-bearing URLs, permissive credentialed CORS, missing per-channel/event authorization, authorization not revoked after logout, event/replay injection via Last-Event-ID, unsafe DOM insertion, private-stream caching and unbounded long-lived connections. EventSource cannot set arbitrary custom request headers, so applications commonly rely on cookies or URL tokens; those patterns require careful review. These are general design risks, not findings against a nonexistent PocketCode stream.

For Slice 1, a persistent server stream is outside approved static intake scope. No source, selected-file metadata or report should silently gain a live network subscription. If a future owner-approved feature needs progress updates, its stream identity, authorization, credential strategy, cross-origin policy, replay semantics, message validation, DOM sink, connection cap, reconnection/backoff and teardown must be explicit. SSE's one-way direction does not make it harmless: opening it makes a network request and receives server-controlled data.

## M237-01 — focused regression proposal (owner-gated)

If the static intake contract is intended to prohibit native SSE:
- Add an inert mutation fixture showing that an inline-script `new EventSource(...)` or direct EventSource identifier remains rejected by the existing rule.
- Add positive controls for harmless UI `addEventListener("message", ...)` and ordinary prose outside script blocks; do not ban generic event names, `message` handlers, or all HTTP reads by association.
- Keep `fetch()`/ReadableStream SSE, aliases and computed access explicitly mapped to their existing separate guard units rather than claiming this single fixture closes them.
- Do not add a new global rule or change checker/test behavior without the owner gate for G2 implementation.

No checker/test/preview/SECURITY changes are made in this audit. M237-01 remains proposed and owner-gated.

## Evidence and disposition

- **VERIFIED:** source pins and line-level checker structure; no EventSource token in the focused tests or preview; no explicit SSE policy in SECURITY.md; current WHATWG/MDN/OWASP protocol facts cited above.
- **NOT RUN:** checker, unit tests, CI, browser, server, stream, network, credential, cross-origin, replay, device or production validation.
- No provider, host, account, paid service, workload, deployment, spend, PR or Issue #1 action.
- Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED. Static source evidence does not satisfy execution, isolation, provider, browser or device acceptance.
