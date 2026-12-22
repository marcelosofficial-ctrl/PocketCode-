# STATE: PocketCode

Updated: 2026-12-21 after T3 model-only derivation. Current facts; see INDEX.md for detailed evidence.

## Current authoritative interoperability queue (2026-12-21)

T1, T2, T3, T4 and T5 model-only derivations are complete; **T6 is next**. T4 report: `AI_COLLAB/CHATGPT_ISSUE1_T4_MODEL_ONLY_DERIVATION_20261221.md`. T4 distinguishes attempt-level correction parentage from same-attempt receipt revision, preserves A evidence/artifacts, and requires B-scoped evidence. Concrete correction-parent schema and typed authorization remain unresolved. T5 report: `AI_COLLAB/CHATGPT_ISSUE1_T5_MODEL_ONLY_DERIVATION_20261221.md`. T5 derives D-INT-03A currentness independently of completion/arrival order: B remains current when A arrives late, including B failure or INCOMPLETE; A remains separately queryable; unknown authorization ordering remains UNKNOWN. Current helper is per-attempt only; durable selector/order representation remains unresolved. Tests/CI NOT RUN; source/tests unchanged. T3 report: `AI_COLLAB/CHATGPT_ISSUE1_T3_MODEL_ONLY_DERIVATION_20261221.md`. T3 derives transport redelivery versus authorized rerun and same-attempt reconciliation boundaries; exact semantic request classification remains blocked by unresolved D-INT-01B canonical manifest details. Tests/CI NOT RUN; source/tests unchanged. T2 report: `AI_COLLAB/CHATGPT_ISSUE1_T2_MODEL_ONLY_DERIVATION_20261214.md`, blob `409a78ae6b816d1f4b77347a4184ae5720580e29`, checkpoint commit `70479d6b7535d2795f59f325f8a549ce6b337c96`. D-INT-02A invariants and nine abstract scenarios are recorded. Exact identifier grammar, typed authorization schema, single-use/idempotency representation, atomicity/storage/concurrency/recovery and wire bytes remain unresolved; do not invent them. T1 exact approved D-INT-01B draft was not recovered; concrete manifest fields/encoding/order/normalization/golden bytes remain bounded. Owner authorized T1–T7 and T9 extension model-only, one unit per pass; no test edits or execution. T8 unauthorized; D-INT-04 4C deferred. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. U244 paused backlog, not completed/discarded.


## Current gates
- Issue #1 “MVP gate: prove a safe Python run-and-inspect workflow” remains OPEN with seven unchecked acceptance criteria.
- WP-08/WP-09 remain BLOCKED. WP-09 execution profile A/B/D is owner-open; C requires separately approved external OS/VM boundary. No host/runtime or hostile-code boundary selected.
- G2 Units 134–242 are source-pinned audits. M135–M242 are proposals only and owner-gated; no G2 checker/test edits or runs. Current tests NOT RUN.
- Report flags/duration and expiry remain OPEN. D-01..D-04 remain owner decisions. D-INT-01..05 owner selections were recorded 2026-12-13; see the interoperability decision register.

## Product and hard constraints
- Phone-first, provider-neutral AI workflow/control plane.
- $0 only (D-005/D-006). No paid API/provider/host/workload, Apple Developer Program, TestFlight or App Store.
- No runtime/provider/database/transport/storage/new host selected. GitHub Pages is an owner-approved no-spend preview only.
- Explicit user paste/import; no clipboard polling, overlays or automatic capture. Untrusted code needs disposable, externally constrained execution; stock Pyodide/WASM is trusted-light-task only.
- Preserve CommandId, EffectId, DispatchAttemptId, ExecutionId, ObservationSequence, ResultReceiptId/revision and PublicationAttemptId. Unknown/degraded evidence never becomes PASS/FAIL by inference.
- Preserve LOOP/CASE, D-IDs and OD-01..13. PocketCode and RevDev remain separate. PR #2/#3/#4 untouched; no secrets/private data.

## Repository and CI
- Repo `marcelosofficial-ctrl/PocketCode-`; active branch `pocketcode-ai-workflow-director-research-2026-10-28`. Always fetch live HEAD and latest five commits.
- Historical grant-model run #82 / 47030621343 passed 284 tests at SHA `018be711580cbdaafd7d340a8b020fa86288014e`. This does not verify current audit head or adapter/device/CASE acceptance. No current-tree test/CI evidence is claimed.

## Accepted decisions and gates
- D-001 unified PC/phone direction with separate project boundaries; D-002 GitHub as durable source; D-003 no secrets in public repo; D-004 validate before stack commitment; D-005/D-006 $0.
- OD-01..OD-13 adopted 2026-11-11. No live/incremental artifact streaming in MVP; bounded download/share only after full staging, integrity verification and fresh authorization.
- P39 product-policy gate cleared by owner delegation; P39 implementation/adapter conformance gate closed. Model-only journal/receipt slice was separately authorized. No provider calls, device tests, deployment, DNS/settings, PR changes, adapter work or infrastructure selection authorized.
- CASE-04 INCOMPLETE/timed_out; model PASS does not close adapter/canonical CASE acceptance.

## Model, execution and device evidence limits
- WP-05/WP-06 models are sequential/in-memory; trusted tenant/auth, durable history/read-back, HTTP/stream controls and client receipt remain unproven. D-03/D-04/D-07/D-08/D-INT-05 remain OPEN.
- WP-08 resource/teardown design lacks host evidence.
- WP-09 has no runner/worker/API/persistence implementation. Parent↔supervisor and supervisor↔worker channels are distinct; default Worker messages are untrusted. Stock Pyodide is not a hostile-code sandbox. Port reachability, capability graph, state/sequence, crash/queue races and termination remain unproven.
- EventJournal AuthenticatedProducer is model input, not cryptographic verification. In-memory stores/frozen dataclasses are not durable/security boundaries. Report format 1 lets nonzero integer exit override several other statuses; keep format 1 until gated migration.
- Pyodios iPhone: Editor showed PythonError; console probe NOT RUN, cause UNKNOWN. Preserve summary.json; never rerun.
- Pages #17 was static simulation, not runtime; portfolio and PocketCode share one github.io origin; live context UNKNOWN.
- Catrobat Pocket Code and POCO C++ naming collisions verified; Xiaomi POCO scope UNKNOWN; no rename/publication pending clearance.

## Recent G2 coverage
- U204–209: dynamic DOM/CSSOM/stylesheet loading, indirect/computed/aliased invocation, static module imports and alternate clipboard writes.
- U210–240: geolocation, inbound messages, capture/devices, peripherals, notifications, NFC, sensors, payments, Wake Lock, Vibration, Gamepad, XR, GPU, audio/media/speech/print, WebAuthn, Locks/storage/permissions/Push, orientation/fullscreen/PiP, Media Session, WebRTC, EventSource/SSE, WebTransport, WebSocket and WebCodecs.
- U231–241 findings: Push has a broad serviceWorker guard; U236 has an RTCPeerConnection guard but no channel fixture; U237 has an EventSource token guard but no focused fixture; U238 has a WebTransport token guard but no stream/datagram fixture; U239 has a WebSocket token guard but no focused fixture. U240 found no WebCodecs-specific checker pattern or focused fixture and no preview use; codec queues, frame/sample memory, native codec attack surface and capability fingerprinting require explicit policy if ever approved. M240-01 remains owner-gated. M231–M241 remain owner-gated.
- Exact per-unit pins, findings, proposals and limits are indexed in INDEX.md and individual audit files. M135–M241 remain owner-gated. U227 found no Credential Management/WebAuthn API use in the preview and no dedicated checker/test guard. U228 found no preview use or dedicated guard/fixture; M228-01 remains owner-gated. U229 found no read-only StorageManager metadata use or dedicated guard/fixture; M229-01 remains owner-gated. U230 found no Permissions API query/status use or dedicated guard/fixture; M230-01 remains owner-gated. U231 found no Push API use or API-specific guard/fixture; the existing broad serviceWorker token guard blocks the canonical entry path. M231-01 remains owner-gated. U232 found no Screen Orientation API use or API-specific guard/fixture. M232-01 remains owner-gated. U233 found no Fullscreen API use or API-specific guard/fixture; M233-01 remains owner-gated. U234 found no Picture-in-Picture API use or API-specific guard/fixture; M234-01 remains owner-gated. U235 found no Media Session guard/fixture or preview use; M235-01 remains owner-gated. U236 found an existing RTCPeerConnection token guard but no RTCDataChannel fixture or preview use; M236-01 remains owner-gated. U237 found an EventSource token guard but no focused fixture or preview use; M237-01 remains owner-gated. U238 found a WebTransport token guard but no stream/datagram fixture or preview use; M238-01 remains owner-gated. U239 found a WebSocket token guard but no focused fixture or preview use; M239-01 remains owner-gated. U240 found no WebCodecs-specific checker pattern, fixture or preview use; M240-01 remains owner-gated. U241 found no Battery-specific checker pattern, fixture or preview use and no explicit battery policy in SECURITY.md; M241-01 remains owner-gated. U244 remains paused backlog; the owner-authorized T1–T7/T9 sequence takes priority.

- U242 Idle Detection API audit: report `CHATGPT_G2_MOBILE_PREVIEW_IDLE_DETECTION_API_AUDIT_20261212.md` committed from reviewed starting HEAD `e6c7d55ca1d4e55bace3828adc6c25522332cf1a`; report commit `c4b134c5102041167a15abd95bdd54e39f0398ac`. Exact source pins: checker `c001976cca4e243d762e4fc3274d3f0cc6556890`; tests `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6`; preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. No Idle Detection-specific checker guard, focused fixture, preview use or explicit SECURITY policy found. M242-01 remains owner-gated; no checker/test edits or runs. Tests, CI, browser/device/runtime NOT RUN. U242 report and continuity updates are documentation-only.

## Owner research authorization
Public web research is pre-authorized when materially useful. This does not authorize spending, account creation, provider workloads, external submissions or private-data disclosure. Repository reads/writes remain GitHub-connector work.


- U243 Web MIDI API audit: report `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_WEB_MIDI_API_AUDIT_20261213.md`, commit `683d1ba5a2077f1f7175f1b72857cf0b1fbcd34e`, reviewed starting HEAD `c06531732444df8ca10a64293b322e76ad409cca`. Exact pins: checker `c001976cca4e243d762e4fc3274d3f0cc6556890`; tests `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6`; preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. No MIDI-specific guard, fixture, preview use or explicit SECURITY policy identified. M243-01 remains owner-gated. Upstream standards/browser compatibility NOT RESEARCHED; checker/tests/CI/browser/device/runtime NOT RUN. No product code changed. Next U244.


## Owner-selected D-INT decisions and current model-only track (2026-12-13)

D-INT-01 B: execution-context manifest with canonical bytes; any UNAVAILABLE field blocks dispatch. D-INT-02 A: authorized rerun is a new attempt under same command/effect, typed authorization and coordinator-allocated identities; transport redelivery is not rerun. D-INT-03 A: newest authorized attempt is current; failures never restore older attempts; unknown ordering is UNKNOWN. D-INT-04 4A A: historical format 1 baseline; 4B B: format 2 for incompatible changes; 4C DEFER: acknowledgement out of scope. D-INT-05 B: coordinator-measured, not authenticated; producer UNKNOWN; read-back and quarantine required.

Owner authorized model-only derivation for T1–T7 and T9 extension, one unit per pass. T1 abstract derivation is recorded at `AI_COLLAB/CHATGPT_ISSUE1_T1_MODEL_ONLY_DERIVATION_20261213.md`. Exact approved D-INT-01B draft was not recovered; do not invent field lists, encoding, ordering, normalization or golden bytes. No test edits or runs. T1 and T2 are complete; T3 is next. T8 is not authorized. Issue #1 OPEN, seven criteria unchecked. PR #2/#3/#4 untouched. U244 paused backlog.
