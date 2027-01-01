# Unit 1044 — RTCPeerConnection boundary audit

Date: 2027-01-01  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed source pins at commit: `55dbb11e4ee08a9b0f919f4965472ce4a87febf7`  
Scope: source-pinned static inventory; documentation only.

## Executive finding

The pinned preview does not use WebRTC. `RTCPeerConnection` is absent from the checker, tests, preview, and `SECURITY.md`. This audit does not authorize peer connections.

`new RTCPeerConnection` lets script open a peer-to-peer connection. That can open a network channel after static checks have passed. It is distinct from ordinary fetch and from WebSocket.

## Exact source pins

| File | Blob SHA | Scope |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `83b20938a64f38693718e3d394eca012d9a3f59b` | `FORBIDDEN_SCRIPT` and static layout checks |
| `scripts/test_check_mobile_prototype.py` | `cb7d004b87f7b63bae02d79a7bf7218c997edf16` | 252 static `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | preview |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | planning requirements |

Blob SHAs were recomputed from bytes fetched at the reviewed commit. `RTCPeerConnection` was re-scanned on 2027-01-01 and remains absent.

## Verified repository observations

1. `FORBIDDEN_SCRIPT` has no `RTCPeerConnection` or `RTC` pattern. The checker bans network APIs. Those checks read the file text. They do not watch peer-connection construction made later.
2. The test module has no RTCPeerConnection fixture. Not a test run.
3. The preview script does not construct an `RTCPeerConnection`.
4. `SECURITY.md` does not define a WebRTC policy.

**VERIFIED:** no `RTCPeerConnection` guard, fixture, preview use, or SECURITY policy was found.

**INFERRED:** a future `new RTCPeerConnection()` call in inline script is not covered by a WebRTC prohibition. The existing network bans can still fail if those names appear. No claim covers WebSocket or EventSource.

## Boundary and threat considerations

The relevant surface is `new RTCPeerConnection(config)`. A script can establish direct peer connections. The preview's safety argument depends on no network activity beyond the current page.

WebRTC stays outside Slice 1. A future proposal must separately name which peer connections are allowed and how the no-network boundary remains in force. Do not treat the network bans as this API.

Upstream specification and browser support were **NOT RESEARCHED**.

## M1044-01 — bounded regression proposal (owner-gated)

If the owner requires an explicit prohibition:

- Consider a forbidden pattern for `RTCPeerConnection`.
- Add an inert fixture that constructs an RTCPeerConnection without connecting.
- Keep a positive control that the existing network bans remain in force.
- State that lexical checks do not cover WebSocket or EventSource.

M1044-01 does not authorize checker or test edits, WebRTC, telemetry, or a Slice 1 change.

## Evidence classification

- **VERIFIED:** pins; 252 test methods; `RTCPeerConnection` absence.
- **INFERRED:** no WebRTC-specific direct guard.
- **UNKNOWN:** browser support and any future product need.
- **NOT RESEARCHED:** current specification and compatibility.
- **NOT RUN:** checker, tests, CI, browser, WebRTC, runtime, host.
- **UNCHANGED:** no product source, test, preview, or SECURITY file edited. Issue #1 remains OPEN. WP-09 remains BLOCKED. M1044-01 remains owner-gated.

**Unit 1044 result:** a distinct `RTCPeerConnection` boundary is documented. Do not implement M1044-01 without owner approval.
