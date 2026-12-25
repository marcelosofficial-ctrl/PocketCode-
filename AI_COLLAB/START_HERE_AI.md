# START HERE (AI chats): PocketCode
Updated 2026-12-24; T6 model-only derivation complete; next authorized unit T7 (model-only). U244 paused backlog.

## Rules
0. Refresh queue; stale blockers are not evidence.
1. GitHub connector only; no coding workspace/handoff or other-chat messages.
2. One unit per continue; max 6 commits/25 calls.
3. Finish with DONE, SHAs and next step.
4. CI claims need run IDs; label VERIFIED/INFERRED/UNKNOWN/NOT RUN.
5. Ignore empty sources/ and .codex/.chatgpt-projects; retry once, then Contents API; verify branch.
6. No locks/threading; leave PR #2/#3/#4 untouched; files under 1,500 words; no secrets.
7. Finish first unfinished unit; owner-open decisions remain gates, not permission to guess.
8. Owner pre-authorizes relevant public web searches; do not ask again. Research permission does not authorize spend, account creation, provider workloads, external submissions or sharing private data.

## OWNER-AUTHORIZED INTEROPERABILITY TRACK — CURRENT PRIORITY

Owner selections: D-INT-01 B; D-INT-02 A; D-INT-03 A; D-INT-04 4A A / 4B B / 4C DEFER; D-INT-05 B. Owner authorized model-only derivation for T1–T7 and T9 extension, one unit per pass. No test edits or execution. T1 report: `AI_COLLAB/CHATGPT_ISSUE1_T1_MODEL_ONLY_DERIVATION_20261213.md`; abstract assertions recorded, exact approved D-INT-01B draft not recovered, byte-level golden vectors still bounded. T2 report: `AI_COLLAB/CHATGPT_ISSUE1_T2_MODEL_ONLY_DERIVATION_20261214.md`; command/effect identity preservation, fresh coordinator attempt identity, typed scoped authorization, redelivery distinction and replay/concurrency invariants derived at model level. No schema/wire details invented. T1/T2 tests and CI NOT RUN; source/tests unchanged. T3 report: `AI_COLLAB/CHATGPT_ISSUE1_T3_MODEL_ONLY_DERIVATION_20261221.md`; T3 is complete at abstract model level, with redelivery/rerun/reconciliation boundaries derived and D-INT-01 semantic-byte details still blocked. T4 report: `AI_COLLAB/CHATGPT_ISSUE1_T4_MODEL_ONLY_DERIVATION_20261221.md`; correction lineage and prior-evidence isolation are derived at abstract model level. T5 report: `AI_COLLAB/CHATGPT_ISSUE1_T5_MODEL_ONLY_DERIVATION_20261221.md`; D-INT-03A currentness is separated from per-attempt projection: newest authorized B remains current despite reverse completion/late A, and failure/incomplete never falls back. Exact durable authorization order/selector schema remains UNKNOWN. T6 report: `AI_COLLAB/CHATGPT_ISSUE1_T6_MODEL_ONLY_DERIVATION_20261224.md`; reserved-manifest digest must bind exactly into receipts for the attempt; mismatch/missing rejects; exact replay idempotent; changed manifest cannot become a revision for the same attempt. Concrete reserved-record format and compatibility decision for omission remain UNKNOWN. T7 is next. T8 unauthorized; Issue #1 remains OPEN. U244 is paused backlog, not completed or discarded.

## APPROVED QUEUE
1. [DONE] Grant-model tests: envelope identity, transition replay/order and outbox idempotence, event preservation and unknown-identity rejection. Exact-head Actions run 47030621343 passed 284 tests at 018be71.
2. [DONE — Issue #5 closed] Exact-head run 47030621343 (#82) verified SHA 018be711580cbdaafd7d340a8b020fa86288014e, Python 3.12.16, 284/284 tests; both jobs passed and mirror skipped. Later docs-only commits are not covered.

## BACKLOG (the project continues here when the list above is all DONE)
1–72. [DONE] Historical gates; see INDEX and Issue #1.

73–84. [DONE] Slice 1 planning, preview implementation, validation and accessibility foundations.
85–100. [DONE] Preview disclosure, inventory, safe rendering, metadata, picker/status/accessibility.
101–120. [DONE] Slice 1 clipboard, sample provenance, draft/inventory isolation, picker lifecycle, status announcements and focus arbitration; detail in CHECKPOINT/INDEX.
121. [DONE] WP-00 source-grounded readiness review: nine identity, policy, provider, durability, time, artifact, publication, retention and authentication findings. No tests/CI/integration or external review consensus. Review: CHATGPT_WP00_IMPLEMENTATION_READINESS_REVIEW_20261207.md.
122. [DONE] WP-01 ChatGPT D-01..D-04 packet delta audit. All four remain OPEN; clarified CASE-04 timeout wording, D-03 case/output matrix gap, D-04 tenant/authentication/sequence boundary and distinct D-INT/OD namespaces. No owner decisions, schema freeze, tests or implementation. Audit: CHATGPT_WP01_D01_D04_DECISION_PACKET_DELTA_AUDIT_20261207.md.
123. [DONE] WP-02 pure contract/reducer test inventory; source-pinned suites and validation gaps. No source/test edits or runs. Audit: CHATGPT_WP02_PURE_CONTRACT_REDUCER_TEST_INVENTORY_20261207.md.
124. [DONE] WP-03 policy-at-dispatch audit; fake dispatch has no required/applied revision binding; D-05 BLOCKED. Audit: CHATGPT_WP03_POLICY_AT_DISPATCH_AUDIT_20261207.md.
125. [DONE] WP-04 D-06/DR-01..12 audit. Fake outbox and pure reconciliation helper cover model branches only; no tenant-scoped persistence, process restart/concurrency or provider proof. D-06 proposed/owner review required; WP-04 BLOCKED. Timestamp-gap packet is stale: active source/tests reject missing/invalid reconciliation times. Audit: CHATGPT_WP04_DURABLE_RESERVATION_RECOVERY_AUDIT_20261207.md.
126. [DONE] WP-05 trusted evidence/report-history audit: producer identity is caller-supplied, tenant scope absent and report history is in-memory only. D-04/D-08 OPEN; WP-05 BLOCKED. Audit: CHATGPT_WP05_TRUSTED_EVIDENCE_REPORT_HISTORY_AUDIT_20261207.md.
127. [DONE] WP-06 D-03/D-07 AR-01..14 source audit; in-memory release only, no trusted tenant/auth, durable read-back or safe HTTP delivery. D-03/D-07/D-INT-05 OPEN; WP-06 BLOCKED. Audit: CHATGPT_WP06_ARTIFACT_PUBLICATION_RELEASE_AUDIT_20261207.md.
128. [DONE] WP-07 device/canonical readiness audit; LOOP/CASE mapped, no host/device acceptance. WP-07 BLOCKED. Audit: CHATGPT_WP07_DEVICE_ACCEPTANCE_READINESS_AUDIT_20261207.md.
129. [DONE] WP-08 PC-EXT-02/04/08/09 source audit; RES/TDN designs only, no host/provider evidence. WP-08 BLOCKED. Audit: CHATGPT_WP08_RESOURCE_CONTAINMENT_TEARDOWN_AUDIT_20261207.md.
130–217. [DONE] WP-09/G2 source audits; see INDEX.md and individual reports. Coverage: model/checker identity and dispatch (U134–175); browser persistence/navigation/resources (U176–191); report, receipt, file, share, messaging and API-guard gaps (U192–209); geolocation, capture, peripherals, notifications, NFC, sensors and payment (U210–217). M135–M241 remain owner-gated; no G2 checker/test edits or runs. WP-09 BLOCKED; implementation unauthorized.


218. [DONE] Screen Wake Lock API audit: direct request/sentinel lifecycle lacks a dedicated checker guard/fixture; current preview unused. M218-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_SCREEN_WAKE_LOCK_API_AUDIT_20261211.md.
219. [DONE] Vibration API audit: direct navigator.vibrate haptic output/cancellation lacks a dedicated checker guard/fixture; current preview unused. M219-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_VIBRATION_API_AUDIT_20261211.md.


220. [DONE] Gamepad API audit: direct controller input/events and GamepadHapticActuator output have no dedicated checker guard/fixture; preview unused. M220-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_GAMEPAD_API_AUDIT_20261211.md. Commit: `802d8dd56269f56027a13d03ff4693fba0beca9f`.


221. [DONE] WebXR session/spatial-tracking audit: direct navigator.xr session and pose access lack checker guard/fixture; preview unused. M221-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_WEBXR_SESSION_SPATIAL_TRACKING_AUDIT_20261210.md. Commit: `965b8f2963a3811a730968f390bb9034b5e06e3a`.


222. [DONE] WebGPU compute/rendering audit: direct navigator.gpu adapter/device, resource, queue and compute APIs lack checker guard/fixture; preview unused. M222-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_WEBGPU_COMPUTE_RENDERING_AUDIT_20261210.md. Commit: `caf013dbb64529fae5c5fb71cf3a58c7c07bb175`.

223. [DONE] Web Audio graph/output audit: direct AudioContext/OfflineAudioContext creation, graph processing and output lifecycle lack checker guard/fixture; preview unused. M223-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_WEB_AUDIO_OUTPUT_PROCESSING_AUDIT_20261211.md.
224. [DONE] HTML media-element playback/autoplay audit: direct audio/video elements and play()/autoplay lack checker guard/fixture; preview unused. M224-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_HTML_MEDIA_ELEMENT_PLAYBACK_AUDIT_20261210.md. Commit: `445a72f475d895659cdd191d74c332aed1d4802e`.
225. [DONE] Web Speech API recognition/synthesis audit: direct SpeechRecognition and speechSynthesis interfaces lack checker guard/fixture; preview unused. M225-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_WEB_SPEECH_API_AUDIT_20261210.md. Commit: `1ec035386998e562a2ae89e58a2f574c53135b81`.
226. [DONE] Window.print dialog/print lifecycle audit: direct print invocation and before/after-print hooks lack checker guard/fixture; preview unused. M226-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_WINDOW_PRINT_DIALOG_AUDIT_20261211.md. Commit: `5715182f3c6244134b8c31f08d3d5b569ecf0b0f`.
227. [DONE] Credential Management/WebAuthn audit: navigator.credentials get/create/store and passkey ceremony APIs lack dedicated checker/test guard; preview unused. M227-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_CREDENTIAL_MANAGEMENT_WEBAUTHN_AUDIT_20261211.md.

228. [DONE] Web Locks API request/query and callback-held lock lifecycle audit; no dedicated checker/test guard or preview use. M228-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_WEB_LOCKS_API_AUDIT_20261211.md.
229. [DONE] StorageManager estimate()/persisted() read-only origin storage metadata audit; no dedicated checker/test guard or preview use. M229-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_STORAGE_MANAGER_READ_ONLY_ESTIMATE_PERSISTED_AUDIT_20261211.md. Commit: f26f684cc854bf5432ad30f3677f8c6694dfbc2c.

230. [DONE] Permissions API query/PermissionStatus state and change-observation audit; no dedicated checker/test guard or preview use. M230-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_PERMISSIONS_API_QUERY_AUDIT_20261211.md.

231. [DONE] Push API subscription audit: PushManager/PushSubscription has no API-specific guard/fixture; preview unused. Existing broad `serviceWorker` token guard blocks the canonical path and is preserved. M231-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_PUSH_API_SUBSCRIPTION_AUDIT_20261211.md.

232. [DONE] Screen Orientation API display lock/unlock, type/angle and change-observation audit; no dedicated checker/test guard or preview use. M232-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_SCREEN_ORIENTATION_API_AUDIT_20261211.md.

233. [DONE] Fullscreen API request/exit, state and change/error observation audit; no dedicated checker/test guard or preview use. M233-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_FULLSCREEN_API_AUDIT_20261211.md.

234. [DONE] Picture-in-Picture API request/exit, enabled/active state and enter/leave/resize observation audit; no dedicated checker/test guard or preview use. M234-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_PICTURE_IN_PICTURE_API_AUDIT_20261211.md. Commit: `546db7783a16874d5ebab965e2a586238749a433`.

235. [DONE] Media Session API metadata, playback/position state, platform action handlers and capture-adjacent action/state bridge audit; no dedicated checker/test guard or preview use. M235-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_MEDIA_SESSION_API_AUDIT_20261211.md.

236. [DONE] WebRTC peer-to-peer data-channel send/receive and lifecycle audit. Existing RTCPeerConnection token guard blocks the canonical inline-script identifier; no focused WebRTC fixture or preview use. M236-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_WEBRTC_DATA_CHANNEL_AUDIT_20261212.md. Commit: 21408d2899ec3d4e732429e30a27f13b4d6c20a1.


237. [DONE] EventSource/SSE connection, credentials, receive, replay and reconnect lifecycle audit. Existing EventSource token guard blocks canonical inline-script identifier; no focused fixture or preview use. M237-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_EVENTSOURCE_SERVER_SENT_EVENTS_AUDIT_20261212.md.


238. [DONE] WebTransport API audit: existing WebTransport token guard blocks canonical inline-script constructor spelling; no focused stream/datagram fixture or preview use. M238-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_WEBTRANSPORT_API_AUDIT_20261212.md. Commit: 3047c76ded277ff0a59e8ffbcc702f3aa6d5af48.

239. [DONE] WebSocket API constructor, bidirectional message, buffering and close lifecycle audit. Existing WebSocket token guard blocks canonical inline-script identifier; no focused fixture or preview use. M239-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_WEBSOCKET_API_AUDIT_20261212.md. Commit: 69a5a69434cb347bef9d7333de0110ea570ba34b.


240. [DONE] WebCodecs audio/video/image codec, raw frame/chunk, queue, capability-probing and resource-lifecycle audit; no API-specific checker guard/fixture or preview use. M240-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_WEBCODECS_API_AUDIT_20261212.md.

241. [DONE] Battery Status API audit: no Battery-specific checker guard, focused fixture, preview use or explicit SECURITY.md policy. M241-01 owner-gated; battery telemetry remains outside Slice 1. Audit: CHATGPT_G2_MOBILE_PREVIEW_BATTERY_STATUS_API_AUDIT_20261212.md.


242. [DONE] Idle Detection API audit: system-wide user-idle and screen-lock state, permission/transient-activation requirements, secure-context and Permissions Policy boundaries, 60-second minimum threshold and AbortSignal lifecycle. No Idle Detection-specific checker guard, focused fixture, preview use or explicit SECURITY.md policy identified. M242-01 remains owner-gated; no implementation or test/checker changes/runs. Audit: CHATGPT_G2_MOBILE_PREVIEW_IDLE_DETECTION_API_AUDIT_20261212.md. Report commit: c4b134c5102041167a15abd95bdd54e39f0398ac.

243. [DONE] Web MIDI API audit: no MIDI-specific checker guard, focused fixture, preview use or explicit SECURITY policy. M243-01 owner-gated; no upstream standards/browser compatibility research, implementation or tests. Audit: CHATGPT_G2_MOBILE_PREVIEW_WEB_MIDI_API_AUDIT_20261213.md. Commit: 683d1ba5a2077f1f7175f1b72857cf0b1fbcd34e.
