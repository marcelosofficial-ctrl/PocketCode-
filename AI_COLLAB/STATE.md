# STATE: PocketCode

Updated: 2026-12-11 after Unit 233. Current facts; see INDEX.md for detailed evidence.

## Current gates
- Issue #1 “MVP gate: prove a safe Python run-and-inspect workflow” remains OPEN with seven unchecked acceptance criteria.
- WP-08/WP-09 remain BLOCKED. WP-09 execution profile A/B/D is owner-open; C requires separately approved external OS/VM boundary. No host/runtime or hostile-code boundary selected.
- G2 Units 134–233 are source-pinned audits. M135–M233 are proposals only and owner-gated; no G2 checker/test edits or runs. Current tests NOT RUN.
- Report flags/duration, manifest schema/canonicalization and expiry remain OPEN; D-01..D-04 remain owner decisions.

## Product and hard constraints
- Phone-first, provider-neutral AI workflow/control plane. Candidate flow: explicit paste/import → bounded execution → truthful evidence/artifacts → copyable report → corrected rerun as a distinct attempt.
- $0 only (D-005/D-006). No paid API/provider/host/workload, Apple Developer Program, TestFlight or App Store.
- No runtime/provider/database/transport/storage/new host selected. GitHub Pages is an owner-approved no-spend preview only.
- Explicit user paste/import; no clipboard polling, overlays or automatic capture. Untrusted code needs disposable, externally constrained execution; stock Pyodide/WASM is trusted-light-task only.
- Preserve CommandId, EffectId, DispatchAttemptId, ExecutionId, ObservationSequence, ResultReceiptId/revision and PublicationAttemptId. Unknown/degraded evidence never becomes PASS/FAIL by inference.
- Preserve LOOP-01..14, CASE-01..16, all D-IDs and OD-01..13. PocketCode and RevDev remain separate. PR #2/#3/#4 owner-controlled and untouched. No secrets/private data in public repo.

## Repository and CI
- Repo `marcelosofficial-ctrl/PocketCode-`; active branch `pocketcode-ai-workflow-director-research-2026-10-28`. Always fetch live HEAD and latest five commits.
- Historical grant-model run #82 / 47030621343 passed 284 tests at SHA `018be711580cbdaafd7d340a8b020fa86288014e`. This does not verify current audit head or adapter/device/CASE acceptance. No current-tree test/CI evidence is claimed.

## Accepted decisions and gates
- D-001 unified PC/phone direction with separate project boundaries; D-002 GitHub as durable source; D-003 no secrets in public repo; D-004 validate before stack commitment; D-005/D-006 $0.
- OD-01..OD-13 adopted 2026-11-11. No live/incremental artifact streaming in MVP; bounded download/share only after full staging, integrity verification and fresh authorization.
- P39 product-policy gate cleared by owner delegation; P39 implementation/adapter conformance gate closed. Model-only journal/receipt slice was separately authorized. No provider calls, device tests, deployment, DNS/settings, PR changes, adapter work or infrastructure selection authorized.
- CASE-04 remains INCOMPLETE / timed_out. Model PASS never closes adapter or canonical CASE acceptance.

## Model, execution and device evidence limits
- WP-05/WP-06 models are sequential/in-memory; trusted tenant/auth, durable history/read-back, HTTP/stream controls and client receipt remain unproven. D-03/D-04/D-07/D-08/D-INT-05 remain OPEN.
- WP-08 resource limits, teardown and orphan recovery are design requirements, not host evidence.
- WP-09 has no runner/worker/API/persistence implementation. Parent↔supervisor and supervisor↔worker channels are distinct; default Worker messages are untrusted. Stock Pyodide is not a hostile-code sandbox. Port reachability, capability graph, state/sequence, crash/queue races and termination remain unproven.
- EventJournal AuthenticatedProducer is model input, not cryptographic verification. In-memory stores/frozen dataclasses are not durable/security boundaries. Report format 1 lets nonzero integer exit override several other statuses; keep format 1 until gated migration.
- Owner-reported Pyodios iPhone: app 1.1.0 Build 7, Pyodide 314.0.5, Python 3.14.2; Editor showed PythonError. Console probe NOT RUN; cause/worker topology UNKNOWN. Preserve matching summary.json; never rerun artifact-producing attempt.
- Pages preview last successful run #17 / 39433670146 was static simulation from main SHA 90cc378df1f7c7f1b5f5535c322eddcfbfb9b26c, not app runtime. PocketCode and portfolio Pages share one github.io origin. Live headers/scripts/device context UNKNOWN.
- Official Catrobat Pocket Code and POCO C++ naming/search collisions verified; Xiaomi POCO trademark scope UNKNOWN. No rename or PoCo publication pending direct clearance.

## Recent G2 coverage
- U204 dynamic DOM resource-loading sinks; U205 CSSOM resource mutations; U206 constructable stylesheet adoption; U207 indirect API invocation; U208 static module imports; U209 alternate clipboard writes; U210 geolocation; U211 inbound message receivers; U212 media capture/device enumeration; U213 Bluetooth/USB/Serial/HID; U214 direct Notifications API permission/display; U215 Web NFC tag access (scan/write/permanent read-only); U216 device motion/orientation and Generic Sensor readings; U217 Payment Request construction, payment UI and response data; U218 Screen Wake Lock request and sentinel lifecycle; U219 Vibration API haptic output/cancellation; U220 Gamepad controller input/events and actuator output; U221 WebXR session/spatial tracking; U222 WebGPU compute/rendering; U223 Web Audio graph/output and processing. U224 HTML media playback; U225 Web Speech; U226 Window.print and print lifecycle; U227 Credential Management/WebAuthn; U228 Web Locks API; U229 StorageManager estimate()/persisted() read-only metadata; U230 Permissions API query/PermissionStatus state and change observation; U231 PushManager/PushSubscription subscription lifecycle and endpoint/key metadata; U232 Screen Orientation display lock/unlock, type/angle and change observation; U233 Fullscreen API request/exit, fullscreen state and change/error observation.
- Exact per-unit pins, findings, proposals and limits are indexed in INDEX.md and individual audit files. M135–M233 remain owner-gated. U227 found no Credential Management/WebAuthn API use in the preview and no dedicated checker/test guard. U228 found no preview use or dedicated guard/fixture; M228-01 remains owner-gated. U229 found no read-only StorageManager metadata use or dedicated guard/fixture; M229-01 remains owner-gated. U230 found no Permissions API query/status use or dedicated guard/fixture; M230-01 remains owner-gated. U231 found no Push API use or API-specific guard/fixture; the existing broad serviceWorker token guard blocks the canonical entry path. M231-01 remains owner-gated. U232 found no Screen Orientation API use or API-specific guard/fixture. M232-01 remains owner-gated. U233 found no Fullscreen API use or API-specific guard/fixture; M233-01 remains owner-gated. Next U234.

## Owner research authorization
Public web research is pre-authorized when materially useful. This does not authorize spending, account creation, provider workloads, external submissions or private-data disclosure. Repository reads/writes remain GitHub-connector work.
