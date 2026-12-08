# STATE: PocketCode

Updated: 2026-12-08 after Unit 175. Current facts; see INDEX.md for sources/history.

## Current gates (Units 133–175)
- WP-09 profile A/B/D remains owner-open; C requires a separately approved external OS/VM boundary. See CHATGPT_WP09_FIRST_EXECUTABLE_PROFILE_OWNER_DECISION_PACKET_20261207.md.
- G2: Units 134–175 source-pinned helper audits; M135–M175 remain design proposals only. Latest U175 covers dispatch lookup authority/finality and idempotency-contract exact-boolean gates. Implementation unauthorized; tests NOT RUN. Report flags, non-finite durations, manifest schema/canonicalization and expiry OPEN; D-01..D-04 BLOCKED. WP-08/WP-09 BLOCKED.

## Product and hard constraints
- Phone-first, provider-neutral AI workflow/control plane. MVP candidate: explicit paste/import -> bounded execution -> truthful evidence/artifacts -> copyable report -> corrected rerun as a distinct attempt.
- $0 only (D-005/D-006). No paid API/provider/host/workload, Apple Developer Program, TestFlight or App Store.
- No runtime/provider/database/transport/storage/new host selected. GitHub Pages is an owner-approved no-spend preview only.
- Explicit user paste/import; no clipboard polling, overlays or automatic capture. Untrusted code needs disposable, externally constrained execution; stock Pyodide/WASM is trusted-light-task only.
- Preserve CommandId, EffectId, DispatchAttemptId, ExecutionId, ObservationSequence, ResultReceiptId/revision and PublicationAttemptId. Unknown/degraded evidence never becomes PASS/FAIL by inference.
- Preserve LOOP-01..14, CASE-01..16, all D-IDs and OD-01..13. PocketCode and RevDev remain separate. PR #2/#3/#4 owner-controlled and untouched. No secrets/private data in this public repo.

## Repository and CI
- Repo marcelosofficial-ctrl/PocketCode-; active branch pocketcode-ai-workflow-director-research-2026-10-28. Always fetch live HEAD and latest five commits.
- Latest grant-model source/test commit: 018be711580cbdaafd7d340a8b020fa86288014e (outbox delivery semantics tests); exact-head Actions run #82 / 47030621343 passed 284 tests on that SHA. Earlier model commits remain historical context: 45cb200, ed4d821, 9f0ade8, af0c770, 91c0d12 and a4e27bb. Parent recovery commit 10274bd updated BOOT/recovery rules and confirmed PocketCode naming. The previous 15ea602 IN PROGRESS marker is superseded by completed continuity commits; current branch HEAD is recorded in the latest CHECKPOINT and must be fetched live.
- ed4d821 corrects the stale future-event fixture to use a canonical event, makes changed-payload test use a valid recomputed digest with same event identity, and adds malformed-envelope rejection coverage. Focused grant test file has 30 test methods (static count only).
- Historical run #63 used pinned SHA 319cffef; it does not verify later model changes. Exact-tree tests NOT RUN.
- Historical Actions run #59 (43126974602) passed 266/266 on same pinned historical SHA; not current-head CI or adapter proof.
- **VERIFIED: exact-head Actions run #77 / 46007181395 for commit 208a9ee2aedc1396754578164f01a8770cb9d109 succeeded.** Both unittest and unittest-head checks completed success. The exact-head log confirms full scripts suite: 280 tests, OK (0.431s), Python 3.12.16 / Ubuntu. This verifies the tree at 208a9ee only; it is not adapter/device/CASE acceptance.

## Accepted decisions and gates
- D-001 unified PC/phone direction with separate project boundaries; D-002 GitHub as durable source; D-003 no secrets in public repo; D-004 validate before stack commitment; D-005/D-006 $0.
- OD-01..OD-13 adopted 2026-11-11. No live/incremental artifact streaming in MVP; bounded download/share only after full staging, integrity verification and fresh authorization.
- P39 product-policy gate CLEARED by owner delegation; P39 implementation/adapter conformance gate CLOSED. Owner separately authorized bounded model-only journal/receipt source and test slice. No provider calls, device tests, deployment, DNS/settings, PR changes, adapter work or infrastructure selection authorized.
- CASE-04 remains INCOMPLETE / timed_out. Model PASS never closes adapter or canonical CASE acceptance.

## Current known gaps (model/design evidence, not production proof)

### 2026-12-07 WP-05/WP-06 audits
- U126/U127: journal, receipt, artifact and release models are sequential/in-memory only; trusted tenant/auth, durable history/read-back, HTTP/stream controls and client receipt remain unproven. D-03/D-04/D-07/D-08/D-INT-05 OPEN; RH/AR suites NOT RUN.
- WP-09 Units 130–132: static preview only; no runner/worker/API/persistence implementation. Unit 131 separates parent↔supervisor and supervisor↔worker channels; default Worker messages are untrusted. Unit 132 confirms submitted code/data remain untrusted, unrestricted arbitrary-code execution is an MVP non-goal, and the first executable profile remains owner-open (fixed task recommended for proof only). Port reachability, capability graph, state/sequence, crash/queue races and termination remain unproven. Pyodide 314.0.5/314.0.7 are separate version evidence; stock Pyodide is not a hostile-code sandbox. BLOCKED / NOT IMPLEMENTED / NOT RUN.
- WP-08 Unit 129: resource-limit taxonomy, kill-domain/host log containment, async teardown, provider-generation inventory and orphan-recovery test design reconciled in CHATGPT_WP08_RESOURCE_CONTAINMENT_TEARDOWN_AUDIT_20261207.md. RES-01..10/TDN-01..08 are design labels only; no host/provider observations or tests. PC-EXT-02/04/08/09 BLOCKED; $0/owner gate unchanged.
- Audits: CHATGPT_WP05_TRUSTED_EVIDENCE_REPORT_HISTORY_AUDIT_20261207.md; CHATGPT_WP06_ARTIFACT_PUBLICATION_RELEASE_AUDIT_20261207.md. No tests, CI, storage, provider, host, workload or device actions were performed.
- Grant model (VERIFIED in source at 45cb200, regression tests corrected at ed4d821): identical progress is a semantic no-op; changed progress advances aggregate and appends matching versioned event/outbox records at one in-memory commit point; consumer recomputes canonical event digest and validates source/event identity/version before accepting. Tests cover valid-digest identity collisions and malformed envelope rejection; CI status for these later changes must be pinned to exact SHA. Model is not durable/atomic across processes; producer authentication, relay leases/fences, stale acknowledgements and consumer inbox/restore remain adapter obligations.
- Journal/receipt model: conflicts retain attempted producer issuer/subject/key ID, effect/attempt/fence and timestamps. EventJournal emits immutable effect/attempt-scoped JournalReceiptSnapshot containing journal-global observation/accepted-event high-waters and matching conflict sequence references. Receipt creation derives from journal snapshot, checks identity and binds derived values into fingerprint. A private module-global sentinel is not authenticity boundary; frozen dataclasses only emulate immutability. Live-journal receipt API closes detached stale-snapshot input path; single-owner synchronous append/fence/snapshot ordering is covered by deterministic tests. Host-thread adapters must provide their own lock outside this model. In-memory model only.
- Lifecycle/receipt: execution_projection.py and result_receipts.py are pure/in-memory. Child verdict, job/evidence disposition and artifact disposition remain separate; no integrated authenticated policy/egress barrier, authoritative termination proof or client-generated acknowledgement bound to exact artifact digest/version/range.
- EventJournal AuthenticatedProducer is supplied model input, not cryptographic verification. Report format 1 lets nonzero integer exit override timeout/cancel/rejection/infrastructure/nonterminal status; keep format 1 until gated format-2 migration.
- Opaque-origin Worker acknowledgement proves supervisor called terminate() on its Worker and closed channel only, not native child exit or OS/renderer teardown. Not OD-12 proof; FINISHED/CANCEL_ACK/SHUTDOWN_ACK do not establish durable receipt or artifact release.
- Dispatch/projection helpers were checked against contract; trusted caller owns authentication, persistence, sequence ordering and deduplication. No helper defect established.
- Mobile runner is simulation-only; static checker does not prove browser/device/accessibility/runtime/security behavior.

## Device, origin and naming
- Owner-reported Pyodios iPhone: app 1.1.0 Build 7, Pyodide 314.0.5, Python 3.14.2; Editor showed [Bridge/executePython] PythonError. Console probe NOT RUN; cause/worker topology UNKNOWN. Preserve matching summary.json; never rerun artifact-producing attempt.
- Pages preview last successful run #17 / 39433670146 was static simulation from main SHA 90cc378df1f7c7f1b5f5535c322eddcfbfb9b26c, not app runtime. PocketCode and portfolio Pages share one github.io origin. No secrets, tokens, private source or authority there; live headers/scripts/device context UNKNOWN.
- O-7: official Catrobat Pocket Code and POCO C++ naming/search collisions verified; Xiaomi POCO trademark scope UNKNOWN. No rename or PoCo publication pending direct clearance.

## 2026-12-04 Issue #1 owner decision preparation
Owner packet compares Pyodios/Pyodide, native CPython, local WASM/PWA, remote disposable execution, remote PC and simulation, separating backend, host and hostile-code proof. No candidate selected; D-004 active, D-005 $0. Device/build, claim and finite actions remain owner decisions. Preserve Pyodios artifact; no probe or rerun authorized.

## 2026-12-08 G2 current status
- Units 134–176 refreshed exact-head helper coverage. M135–M176 remain owner-gated proposals; no G2 source/test edits or test/CI runs. Issue #1 OPEN.
- U159–164: manifest public-view, seed-head identity, consumer identity, release-operation allowlist, bytearray snapshot and report check-list boundaries.
- U165–167: retained collection-view gaps in release grants/events, EventJournal events/conflicts, and FakeOutboxStore.records. Each exposes fresh tuples of frozen records; proposals test retained-view stability.
- U168: advance_receipt_head() validation matrix proposal; exact pins in its audit. No edits/runs.
- U169 exact pins: fake_outbox.py bc31c2c241ce898374cbb145963e9fd12150c194; test_fake_outbox.py a99bf56978931af92f8823b6301cdd1ca195cf00. acknowledge() omits negative-time validation and dereferences non-Lease tokens before validation, unlike _require_current_lease(). M169-01 proposes fail-closed/no-mutation tests; no edits/runs.
- U170 exact pins: result_receipts.py fb35c47e5b423f2b56b6631095b24a595b0a8a18; test_result_receipts.py 5ddf77b52c3e8419c13e99210a327e0a87d3405e. complete_release_transfer() has a leading SHA-256 fullmatch guard; focused tests lack malformed type/shape and rejection-state snapshot assertions. M170-01 proposes a malformed digest matrix; no edits/runs. Next Unit 171.

## Unit 174 — sample handoff checker
- Exact pins: check_sample_handoff.py 9468e650f5f26562b8c4f11e3002d608193e0c24; test_check_sample_handoff.py ca80450e18f8f0137ee2834bd1f3287cc2ee29b9; index.html ea4715d92c53825e835a54dda21828206e8f2946.
- Direct writes/simple alias covered; Object.assign, Reflect.set and setRangeText indirect value writes are not matched. M174-01 proposes mutation regressions; no source/test/HTML edits or tests/CI/JS/browser runs. G2 implementation unauthorized. Next U175.

## Unit 175 — dispatch exact-boolean gates
- Exact pins: dispatch_reconciliation.py 165d141bc6ab47ad9d19d1ba537ab0e3e39aa16d; test_dispatch_reconciliation.py 7bcfa95c5a077b3a5d31825f0db73f593ac4d6a9. Six flags require literal True; false cases and positive defaults exist, but truthy-nonboolean rejection coverage is incomplete. M175-01 proposes isolated regression matrix; no source/test edits or tests/CI/provider/browser/device runs. G2 implementation unauthorized. Next U176.

## Unit 176 — mobile preview cookie-persistence guard
- Exact pins: check_mobile_prototype.py c001976cca4e243d762e4fc3274d3f0cc6556890; test_check_mobile_prototype.py 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; index.html ea4715d92c53825e835a54dda21828206e8f2946.
- FORBIDDEN_SCRIPT and the focused persistence test omit document.cookie writes and cookieStore.set(). Current HTML has no cookie API references; M176-01 proposes narrow mutation regressions. Source/test/HTML unchanged; checker/tests/CI/browser/device NOT RUN. G2 implementation unauthorized. Next U177.

## Historical journal/research corrections
- Journal snapshots are scoped in-memory evidence, not durable or security boundaries; snapshot capture may lag later journal state. Historical Actions #63 checked pinned 319cffef, not current source.
- PocketCode remains the owner-selected project name (10274bd); no adapter/provider/device/PR or canonical acceptance follows from that decision.
