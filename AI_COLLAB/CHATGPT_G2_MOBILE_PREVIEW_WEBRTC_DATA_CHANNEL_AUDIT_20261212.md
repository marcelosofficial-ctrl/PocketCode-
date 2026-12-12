# Unit 236 — WebRTC peer-to-peer data-channel audit

**Date:** 2026-12-12  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**Reviewed starting HEAD:** 8ccc96130fab16e91b6fe0b87b3010f428619dcb  
**Disposition:** exact-branch static checker/test/preview/security inventory plus official WebRTC specification and MDN review. No peer connection, signaling, ICE gathering, data channel, network transfer or browser/device action.

## Scope and separation

This pass covers the browser WebRTC peer-to-peer data-channel surface:
- RTCPeerConnection.createDataChannel() and inbound datachannel / ondatachannel delivery;
- RTCDataChannel.send() and its string/binary payload forms;
- channel receive message / onmessage, plus open, close, closing, error and bufferedamountlow lifecycle events;
- state/flow-control metadata such as readyState, bufferedAmount, bufferedAmountLowThreshold and binaryType;
- RTCDataChannel.close() and channel teardown.

This is distinct from U196's window/MessagePort/BroadcastChannel cross-context messaging, U211's inbound cross-context message listeners, U212's camera/microphone/screen capture and device enumeration, U188–191's ordinary navigation/resource egress, and U224 media-element playback. WebRTC data channels are network-connected peer-to-peer transport, not a local MessageChannel and not media capture. U235 covers Media Session metadata and platform action routing, not peer transport. The broader peer-connection/signaling/ICE/SDP/track/stats surfaces are not exhaustively audited here; aliases/computed/indirect forms remain covered by their separate prior units, not proven closed by this report.

## Exact source pins and branch reconciliation

The active branch ref resolves to reviewed starting HEAD 8ccc96130fab16e91b6fe0b87b3010f428619dcb. This is the U235 Media Session audit/continuity commit, one commit ahead of U234's final checkpoint 16dcce05a6cb07e9643f2bb0dfdbd219d955abf5. Latest five commits: 8ccc961 (U235 report and continuity), 16dcce0 (U234 checkpoint), 546db77 (U234 report), efa2e96 (U234 state), a66c2a7 (U233 checkpoint).

| File | Blob SHA | Inspection |
|---|---|---|
| scripts/check_mobile_prototype.py | c001976cca4e243d762e4fc3274d3f0cc6556890 | 812 lines; FORBIDDEN_SCRIPT and inline-script scan |
| scripts/test_check_mobile_prototype.py | 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6 | 1,431 lines; 252 statically counted test_* methods |
| prototypes/mobile-runner/index.html | ea4715d92c53825e835a54dda21828206e8f2946 | 224-line intake preview |
| SECURITY.md | e4009c48bd474b1106e253ea25f1f2fb769f3d7a | 36-line security requirements |

All four source blobs were fetched from the active branch and match U235's pins. The focused test module and preview contain no WebRTC-specific token in this scope.

## Verified repository observations

1. The checker's FORBIDDEN_SCRIPT tuple at lines 17–25 explicitly includes the regex token for RTCPeerConnection (alongside WebSocket, EventSource and WebTransport). The tuple is applied to extracted inline-script text. A canonical inline script spelling new RTCPeerConnection(...) is therefore rejected by the existing broad token rule; this is existing protection, not a newly discovered total absence of WebRTC coverage.
2. The checker has no explicit RTCDataChannel, createDataChannel, ondatachannel, datachannel, bufferedAmount or RTCDataChannel.send() predicate. The test file has no occurrence of RTCPeerConnection, RTCDataChannel, createDataChannel, ondatachannel or the scoped send/receive methods, and no focused WebRTC mutation fixture.
3. The 224-line preview contains no RTCPeerConnection, RTCDataChannel, data-channel event, SDP/ICE or WebRTC API reference.
4. SECURITY.md requires outbound-network restriction for future execution services but does not explicitly state a no-WebRTC/no-peer-to-peer-data-channel policy for the static intake preview.
5. U196/U211 concern browsing-context/channel messaging, not remote peer transport. U212 concerns capture/enumeration, not RTCDataChannel data transfer.

**VERIFIED:** an existing direct-identifier guard for RTCPeerConnection; no WebRTC-specific focused fixture; no WebRTC API use in the preview; and no explicit data-channel policy in SECURITY.md.

**INFERRED:** the existing token guard blocks the ordinary direct identifier form in inline script, but it does not establish an API-complete policy for RTCDataChannel operations or every indirect/aliased route. A script handed an RTCDataChannel object by some future integration could call send() or register receive handlers without spelling RTCPeerConnection; the present repository has no such integration or channel. This is not evidence of current network transfer or a live peer.

## Technical and product significance

The W3C WebRTC specification describes the peer-to-peer data API as generic application-data transfer between peers. An RTCDataChannel is created through an RTCPeerConnection factory method or delivered by a datachannel event. It is bidirectional; send() accepts strings and binary data, while message events deliver peer-provided data. Reliability/order settings, channel state and buffering affect delivery semantics. MDN confirms this is a network channel, not a same-page local messaging primitive.

WebRTC data-channel transport uses SCTP over DTLS; encrypted transport is a transport confidentiality/integrity property, not application authorization, peer identity assurance, safe-content validation, or a reason to permit data egress in a static intake preview. The W3C specification also discusses network-context/IP-address exposure as a WebRTC privacy consideration. WebRTC setup depends on signaling and ICE connectivity; those mechanisms and actual network exposure are outside this bounded source audit. No claim is made that a data channel is automatically established or that an unknown peer can reach this preview.

For Slice 1, no peer-to-peer networking is required. Source drafts and selected-file metadata remain session-only and should not acquire an implicit network channel. A no-WebRTC rule is consistent with the existing network-denial posture, but the exact checker coverage and any future integration should be owner-decided.

## M236-01 — focused regression proposal (owner-gated)

If the intake-preview contract is intended to prohibit WebRTC data channels:
- add an inert source-mutation fixture proving the existing RTCPeerConnection token rule rejects a canonical constructor;
- decide whether a separate narrow rule/fixture is needed for RTCDataChannel operations and channel lifecycle handlers, particularly createDataChannel, ondatachannel, channel.send() and message reception when a channel object is supplied externally;
- include positive controls for ordinary local UI click handlers and harmless prose containing words such as “peer” or “channel”;
- do not ban generic .send(), all message listeners, or unrelated local channel abstractions.

All fixtures should be inert strings passed to the static checker. Do not create a peer connection, perform SDP offer/answer, gather ICE candidates, contact STUN/TURN/signaling services, construct a data channel, send/receive data, or run browser/device tests. Keep alias/computed/indirect invocation questions within their existing separate scopes.

**Owner gate:** M236-01 is a proposal only. It does not authorize checker/test edits or runs, WebRTC setup, signaling, network activity, peer identity/policy design, media capture, deployment changes, or runtime/provider/host/storage/transport/origin selection.

## Evidence and limits

- **VERIFIED:** branch starting HEAD and latest-five snapshot; exact checker/test/preview/SECURITY pins; existing RTCPeerConnection token guard; absence of scoped test fixtures and preview use; 252 static test-method count.
- **INFERRED:** canonical inline-script peer-connection identifier use is caught by the existing token rule; data-channel method/event coverage is not independently specified.
- **UNKNOWN:** actual browser support in any target wrapper, deployed CSP/Permissions Policy, signaling design, ICE/STUN/TURN behavior, peer reachability, external channel-object injection, and future product need.
- **NOT RUN:** checker, Python tests, CI, browser, peer connection, signaling, SDP, ICE, network observation, data transfer, media capture, device, runtime, provider or host validation.
- **UNCHANGED:** no checker, test, preview, SECURITY, deployment, runtime, provider, storage, transport, origin or host edits; no spend, account, workload or external submission.
- **OWNER GATE:** M236-01 remains owner-gated. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 236 result:** WebRTC data channels are a distinct peer-to-peer network-transfer boundary. The checker already blocks the canonical RTCPeerConnection identifier, but the focused suite has no WebRTC fixture and no separate RTCDataChannel policy. Next: Unit 237 — refresh the live queue and inspect another genuinely unreviewed boundary.

## Public technical references

- W3C, [WebRTC: Real-Time Communication in Browsers](https://www.w3.org/TR/webrtc/) — peer-to-peer data API, channel lifecycle, transport and security/privacy considerations.
- MDN, [RTCDataChannel](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel) — bidirectional peer-to-peer data channel and event surface.
- MDN, [RTCPeerConnection.createDataChannel()](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/createDataChannel) — channel creation and negotiation behavior.
- MDN, [RTCDataChannel.send()](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/send) — payload types, buffering and send errors.
- MDN, [RTCPeerConnection: datachannel event](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/datachannel_event) — remote-created channel delivery.
