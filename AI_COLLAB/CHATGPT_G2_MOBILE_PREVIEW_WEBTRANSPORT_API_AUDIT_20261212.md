# Unit 238 — WebTransport API audit

**Date:** 2026-12-12  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**Reviewed starting HEAD:** 04f4f1d5db15910fcc0a6f139641ae20bc8424fe  
**Disposition:** exact-branch static checker/test/preview/security inventory plus current W3C and MDN review. No WebTransport session, HTTP/3/HTTP/2 request, stream, datagram, network transfer, certificate override, server, browser or device action was created.

## Scope and separation

This pass covers the browser WebTransport API: the `WebTransport` constructor and URL/options; session readiness, closure and draining; reliable outgoing/incoming unidirectional and bidirectional streams; unreliable datagram send/receive; stream readers/writers, abort/cancel and backpressure; close/error behavior; and optional server-certificate-hash authentication.

WebTransport is a browser-to-server network transport with multiple reliable streams and unreliable datagrams. It is distinct from U236 WebRTC peer-to-peer data channels, U237 EventSource/SSE one-way event streams, WebSocket's message-oriented bidirectional channel, fetch/ReadableStream application streaming, and U196/U211 local or browsing-context messaging. This audit does not re-audit those transports or claim aliases/computed/indirect invocation are comprehensively closed; those are separately scoped prior units.

## Exact source pins and branch reconciliation

The active branch's prior U237 checkpoint is HEAD `04f4f1d5db15910fcc0a6f139641ae20bc8424fe`. Compare against U237's reviewed starting HEAD `2d1944fb84a09187063b0501d264d1b595b08381`: branch is four commits ahead, zero behind, and the four changes are the U237 report plus the five continuity files. This confirms the prior checkpoint is the current reviewed baseline; no unrelated source drift was found in that comparison.

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | 812 lines; forbidden-script tuple and inline-script scan |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 1,431 lines; 252 statically counted `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224-line static intake preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | 36-line security requirements |

All four files were fetched from the active branch. The focused test module, preview and SECURITY policy contain no WebTransport-specific reference, datagram policy or stream policy.

## Verified repository observations

1. The checker's `FORBIDDEN_SCRIPT` tuple includes the word-boundary token `WebTransport` (line 19), and the checker applies its patterns to the concatenated contents of extracted inline `<script>` blocks (around lines 149–155). An ordinary direct `new WebTransport(...)` spelling in inline script is therefore caught by an existing broad lexical guard.
2. There is no WebTransport-specific predicate for `createBidirectionalStream()`, `createUnidirectionalStream()`, `incomingBidirectionalStreams`, `incomingUnidirectionalStreams`, `datagrams`, `createWritable()`, `getWriter()`, stream reads/writes, abort/cancel, or session lifecycle. The 1,431-line test module has 252 test methods but no occurrence of `WebTransport`, `datagrams`, `incomingUnidirectionalStreams` or `createBidirectionalStream`; there is no focused WebTransport mutation fixture.
3. The 224-line preview contains no WebTransport reference. Its approved static intake workflow has no requirement for remote transport, streaming execution, peer messaging or datagrams.
4. `SECURITY.md` requires outbound-network restriction, resource limits and cleanup before any public execution service, but has no explicit WebTransport prohibition or transport-specific session, stream, datagram, origin, server-authentication or teardown policy.
5. The token guard is lexical and confined to inline script text. It does not prove coverage of aliases, computed properties, externally supplied transport objects, dynamically generated code outside the scanned surface, or other routes that could be used to obtain a network-capable object. The report makes no claim that WebTransport is currently instantiated or that any connection exists.

**VERIFIED:** broad direct-identifier guard; no focused WebTransport fixture; no preview use; no explicit WebTransport policy in SECURITY.md; exact source pins above.  
**INFERRED:** canonical direct identifier use in an inline script is blocked by the current token pattern. This is not API-complete coverage of stream/datagram operations or all invocation paths.

## Protocol and security implications

The W3C WebTransport Candidate Recommendation Snapshot (30 July 2026) specifies sessions over HTTP/3 or HTTP/2, multiple streams, reliable in-order byte streams, and unreliable datagrams. A stream is a byte sequence, not a preserved message boundary: applications needing messages must add framing. The API exposes incoming/outgoing unidirectional and bidirectional streams, datagrams, session readiness/closure/draining and close behavior. MDN describes the API as available only in secure contexts and notes that browser support can vary by API surface and older versions.

Transport security is not application authorization. The W3C specification describes TLS confidentiality/integrity and server certificate verification, but explicitly notes that certificate-hash mode does not authenticate the client; an application needing client identity must establish it in-band. Origin information is supplied for server-side filtering. WebTransport can create observable network activity and expose timing/capacity characteristics; shared or pooled connections can create cross-session correlation considerations. Datagrams are intentionally unreliable and may be dropped/reordered; reliable streams still need application framing, quotas and cancellation discipline. A secure transport does not make peer-provided bytes trusted, bound resource use, authorize access to application data, or prevent unwanted egress.

For Slice 1, any WebTransport session or stream is outside the approved static intake contract. Source drafts and metadata-only file inventory must not silently gain a remote network channel. A future owner-approved feature would need explicit endpoint allowlisting, origin/server identity policy, application authentication/authorization, protocol framing and validation, per-session/stream/datagram byte and concurrency limits, deadlines/backpressure, handling of cancellation/draining/abnormal closure, and deterministic teardown. Do not infer that HTTP/3, TLS or browser secure-context restrictions alone satisfy those controls.

## M238-01 — focused regression proposal (owner-gated)

If the static intake contract is intended to prohibit native WebTransport:
- Add inert mutation fixtures for a direct `new WebTransport(...)` constructor and a representative access through a supplied transport object (for example, datagram write or stream creation), with the expected coverage boundary explicitly stated.
- Add positive controls for harmless prose containing “transport”, ordinary local UI event handlers, and generic local `ReadableStream`/`WritableStream` use if those remain permitted.
- Keep alias/computed/indirect invocation, fetch-based streaming and WebSocket policy mapped to their separate audit scopes; do not ban every stream abstraction or generic `.write()`/ `.close()` method.
- Do not add a new global rule or change checker/test behavior without the owner gate for G2 implementation. Any fixture must be inert source text; do not instantiate a transport or contact an endpoint.

## Evidence and disposition

- **VERIFIED:** active-branch source pins; branch comparison; checker token guard and scan boundary; no WebTransport-specific test/preview/security text; current W3C/MDN protocol facts.
- **NOT RUN:** checker, Python tests, CI, browser, WebTransport endpoint, server, HTTP/3/HTTP/2 negotiation, streams, datagrams, network observation, certificate-hash mode, device or production validation.
- No source/test/preview/SECURITY changes, transport/session, provider, host, account, workload, deployment, spend, PR or Issue #1 action.
- Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED. Static source evidence does not satisfy execution, isolation, provider, browser or device acceptance.
- **Owner gate:** M238-01 is a proposal only. It does not authorize checker/test edits or runs, networking, endpoint selection, runtime/provider/host/storage/transport/origin selection, or deployment.

## Public technical references

- W3C, [WebTransport — Candidate Recommendation Snapshot, 30 July 2026](https://www.w3.org/TR/webtransport/) — session/stream/datagram model, lifecycle, protocol mappings and privacy/security considerations.
- MDN, [WebTransport API](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport_API) — concepts, reliable streams, unreliable datagrams and browser support/security-context notes.
- MDN, [WebTransport](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport) — constructor, session properties and methods.
- MDN, [WebTransport constructor](https://developer.mozilla.org/en-US/docs/Web/API/WebTransport/WebTransport) — URL and options.
