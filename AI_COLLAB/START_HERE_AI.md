# START HERE (AI chats): PocketCode
Updated 2026-12-10; through Unit 224; next 225.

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
130–210. [DONE] WP-09/G2 exact-head audits; see INDEX. U153–155 malformed projections; U156 snapshot identity; U157 publication key; U158 journal-drift replay; U159 manifest public-view; U160 seed-head identity; U161 consumer identity; U162 release-operation allowlist; U163 manifest bytearray snapshot; U164 report check-list boundaries; U165–167 retained public-view snapshots; U168–173 validation, lease, digest and identity guards; U174 checker indirect mutation; U175 dispatch exact-boolean gates; U176–178 browser persistence gaps (cookies, CacheStorage/OPFS, window.name); U179 advance_fence identity/atomicity coverage; U180 History API session-state persistence guard; U181 signal-number validation; U182 exit-observation producer/kind text guards; U183 duration policy; U184 notes truncation; U185 publication destination/time guards. U181–U187: projection/report/publication, coordinator observation-lease and outbox terminal-transition audits. U188 identified script-navigation egress APIs omitted by the mobile checker; U189 identified form-submission surfaces; U190 identified declarative navigation markup gaps; U191 identified additional external-resource loading surfaces. M135–M224 remain owner-gated proposals; U192 reconciled pre-existing report_fields tests; U193 audited receipt manifest-digest validation and same-revision replay binding; U194 audited missing File System Access API write guards; U195 audited missing Web Share API egress guards in the mobile-preview checker. U196 audited cross-context postMessage egress; U197 audited computed-property bypasses of invocation-specific API guards; U198 audited function-alias bypasses; U199 audited inline HTML event-handler attributes outside the script-block scan; U200 iframe srcdoc nested-document markup; U201 hyperlink ping egress; U202 worker-constructor alias/computed/Reflect.construct forms; U203 StorageManager persistent-storage request; U204 dynamic DOM resource-loading sinks missed by static-markup checks. M135–M224 remain owner-gated; no G2 edits/runs. WP-09 BLOCKED; implementation unauthorized. U204 audit: CHATGPT_G2_MOBILE_PREVIEW_DYNAMIC_DOM_RESOURCE_LOADING_AUDIT_20261210.md. U205 audited CSSOM stylesheet-rule/declaration mutation sinks not covered by static CSS or DOM-node checks; M205-01 remains owner-gated. U205 audit: CHATGPT_G2_MOBILE_PREVIEW_CSSOM_RESOURCE_LOADING_AUDIT_20261210.md. U206 audited constructable stylesheet creation/replacement/adoption as a separate resource-loading path; M206-01 remains owner-gated. U206 audit: CHATGPT_G2_MOBILE_PREVIEW_CONSTRUCTABLE_STYLESHEET_ADOPTION_AUDIT_20261210.md. U207 audited call/apply/Reflect.apply invocation of forbidden APIs; M207-01 remains owner-gated. U208 audited static import/re-export declarations in inline module scripts not covered by the dynamic-import guard; M208-01 remains owner-gated. U209 audited alternate Clipboard.write/execCommand write paths; M209-01 remains owner-gated. U210 audited geolocation access; M210-01 remains owner-gated. U211 audited inbound cross-context message listeners/handlers, distinct from U196 outbound sends; M211-01 remains owner-gated. U212 audited camera/microphone/screen capture and media-device enumeration; M212-01 remains owner-gated. U213 audited Web Bluetooth/USB/Serial/HID local-peripheral access; M213-01 remains owner-gated. U214 audited direct Notifications API permission/display; M214-01 remains owner-gated. U215 audited Web NFC tag scan/write/irreversible read-only capability; M215-01 remains owner-gated. U216 audited device motion/orientation events and Generic Sensor readings; M216-01 remains owner-gated. U217 audited Payment Request construction, payment UI and response data; M217-01 remains owner-gated. U218 audited Screen Wake Lock request/sentinel lifecycle; M218-01 remains owner-gated. U219 audited direct Vibration API haptic output/cancellation; M219-01 remains owner-gated. Next U224.


218. [DONE] Screen Wake Lock API audit: direct request/sentinel lifecycle lacks a dedicated checker guard/fixture; current preview unused. M218-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_SCREEN_WAKE_LOCK_API_AUDIT_20261211.md.
219. [DONE] Vibration API audit: direct navigator.vibrate haptic output/cancellation lacks a dedicated checker guard/fixture; current preview unused. M219-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_VIBRATION_API_AUDIT_20261211.md.


220. [DONE] Gamepad API audit: direct controller input/events and GamepadHapticActuator output have no dedicated checker guard/fixture; preview unused. M220-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_GAMEPAD_API_AUDIT_20261211.md. Commit: `802d8dd56269f56027a13d03ff4693fba0beca9f`.


221. [DONE] WebXR session/spatial-tracking audit: direct navigator.xr session and pose access lack checker guard/fixture; preview unused. M221-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_WEBXR_SESSION_SPATIAL_TRACKING_AUDIT_20261210.md. Commit: `965b8f2963a3811a730968f390bb9034b5e06e3a`.


222. [DONE] WebGPU compute/rendering audit: direct navigator.gpu adapter/device, resource, queue and compute APIs lack checker guard/fixture; preview unused. M222-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_WEBGPU_COMPUTE_RENDERING_AUDIT_20261210.md. Commit: `caf013dbb64529fae5c5fb71cf3a58c7c07bb175`.

223. [DONE] Web Audio graph/output audit: direct AudioContext/OfflineAudioContext creation, graph processing and output lifecycle lack checker guard/fixture; preview unused. M223-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_WEB_AUDIO_OUTPUT_PROCESSING_AUDIT_20261211.md.
224. [DONE] HTML media-element playback/autoplay audit: direct audio/video elements and play()/autoplay lack checker guard/fixture; preview unused. M224-01 owner-gated. Audit: CHATGPT_G2_MOBILE_PREVIEW_HTML_MEDIA_ELEMENT_PLAYBACK_AUDIT_20261210.md. Commit: `445a72f475d895659cdd191d74c332aed1d4802e`.
