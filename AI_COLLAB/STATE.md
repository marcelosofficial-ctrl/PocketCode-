# STATE: PocketCode

Updated: 2026-12-07. Current facts only; use INDEX.md for source documents and older evidence.

## Product and hard constraints
- Phone-first, provider-neutral AI workflow/control plane for iOS and Android. MVP: explicit paste/import -> bounded execution -> truthful evidence/artifacts -> copyable report for any AI -> corrected rerun as a distinct attempt.
- $0 only (D-005/D-006). No paid API/provider/host/workload, Apple Developer Program, TestFlight or App Store.
- No runtime, provider, database, transport, storage engine or new host selected. GitHub Pages is an owner-approved no-spend preview only.
- Explicit user paste/import; no clipboard polling, overlays or automatic capture. Untrusted code needs disposable, externally constrained execution; stock Pyodide/WASM is trusted-light-task only.
- Preserve CommandId, EffectId, DispatchAttemptId, ExecutionId, ObservationSequence, ResultReceiptId/revision and PublicationAttemptId. Unknown/degraded evidence never becomes PASS/FAIL by inference.
- Preserve LOOP-01..14, CASE-01..16, all D-IDs and OD-01..13. PocketCode and RevDev remain separate. PR #2/#3/#4 owner-controlled and untouched. No secrets/private data in this public repo.

## Repository and CI
- Repo marcelosofficial-ctrl/PocketCode-; active branch pocketcode-ai-workflow-director-research-2026-10-28. Always fetch live HEAD and latest five commits.
- Latest grant-model source/test commit: 018be711580cbdaafd7d340a8b020fa86288014e (outbox delivery semantics tests); exact-head Actions run #82 / 47030621343 passed 284 tests on that SHA. Earlier model commits remain historical context: 45cb200, ed4d821, 9f0ade8, af0c770, 91c0d12 and a4e27bb. Parent recovery commit 10274bd updated BOOT/recovery rules and confirmed PocketCode naming. The previous 15ea602 IN PROGRESS marker is superseded by completed continuity commits; current branch HEAD is recorded in the latest CHECKPOINT and must be fetched live.
- ed4d821 corrects the stale future-event fixture to use a canonical event, makes changed-payload test use a valid recomputed digest with same event identity, and adds malformed-envelope rejection coverage. Focused grant test file has 30 test methods (static count only).
- Actions run #63 (43627174644) associated with source commit 9f0ade8 completed SUCCESS, 266/266, Python 3.12.16 / Ubuntu, but workflow step Check out immutable P40 target checked out fixed historical SHA 319cffef121e327331aeaff59522ae279b112ecc. This verifies only historical tree; not 9f0ade8, af0c770, 91c0d12 or a4e27bb. Exact-tree tests for snapshot changes remain NOT RUN. Workflow edits unauthorized.
- Historical Actions run #59 (43126974602) passed 266/266 on same pinned historical SHA; not current-head CI or adapter proof.
- **VERIFIED: exact-head Actions run #77 / 46007181395 for commit 208a9ee2aedc1396754578164f01a8770cb9d109 succeeded.** Both unittest and unittest-head checks completed success. The exact-head log confirms full scripts suite: 280 tests, OK (0.431s), Python 3.12.16 / Ubuntu. This verifies the tree at 208a9ee only; it is not adapter/device/CASE acceptance.

## Accepted decisions and gates
- D-001 unified PC/phone direction with separate project boundaries; D-002 GitHub as durable source; D-003 no secrets in public repo; D-004 validate before stack commitment; D-005/D-006 $0.
- OD-01..OD-13 adopted 2026-11-11. No live/incremental artifact streaming in MVP; bounded download/share only after full staging, integrity verification and fresh authorization.
- P39 product-policy gate CLEARED by owner delegation; P39 implementation/adapter conformance gate CLOSED. Owner separately authorized bounded model-only journal/receipt source and test slice. No provider calls, device tests, deployment, DNS/settings, PR changes, adapter work or infrastructure selection authorized.
- CASE-04 remains INCOMPLETE / timed_out. Model PASS never closes adapter or canonical CASE acceptance.

## Current known gaps (model/design evidence, not production proof)

### 2026-12-07 WP-05/WP-06 audits
- WP-05 Unit 126: journal/reducer/receipt controls are sequential and in-memory; caller-constructible producer identity is not authentication, tenant scope is absent, and durable report-history/restart/concurrent-version/cross-store publication proof is missing. D-04/D-08 OPEN; RH-01..14 NOT RUN.
- WP-06 Unit 127: artifact/release predicates and grant CAS/fencing reference model are in-memory. Artifact/receipt ownership has no trusted tenant binding; authorization is caller-supplied; independent object read-back, durable transaction, HTTP/stream/range controls, concurrent revocation/race and client receipt are unproven. D-03/D-07/D-INT-05 OPEN; AR-01..14 store/API/HTTP/device proof NOT RUN.
- Audits: CHATGPT_WP05_TRUSTED_EVIDENCE_REPORT_HISTORY_AUDIT_20261207.md; CHATGPT_WP06_ARTIFACT_PUBLICATION_RELEASE_AUDIT_20261207.md. No tests, CI, storage, provider, host, workload or device actions were performed.
- Grant model (VERIFIED in source at 45cb200, regression tests corrected at ed4d821): identical progress is a semantic no-op; changed progress advances aggregate and appends matching versioned event/outbox records at one in-memory commit point; consumer recomputes canonical event digest and validates source/event identity/version before accepting. Tests cover valid-digest identity collisions and malformed envelope rejection; CI status for these later changes must be pinned to exact SHA. Model is not durable/atomic across processes; producer authentication, relay leases/fences, stale acknowledgements and consumer inbox/restore remain adapter obligations.
- Journal/receipt model: conflicts retain attempted producer issuer/subject/key ID, effect/attempt/fence and timestamps. EventJournal emits immutable effect/attempt-scoped JournalReceiptSnapshot containing journal-global observation/accepted-event high-waters and matching conflict sequence references. Receipt creation derives from journal snapshot, checks identity and binds derived values into fingerprint. A private module-global sentinel is not authenticity boundary; frozen dataclasses only emulate immutability. Live-journal receipt API closes detached stale-snapshot input path; single-owner synchronous append/fence/snapshot ordering is covered by deterministic tests. Host-thread adapters must provide their own lock outside this model. In-memory model only.
- Lifecycle/receipt: execution_projection.py and result_receipts.py are pure/in-memory. Child verdict, job/evidence disposition and artifact disposition remain separate; no integrated authenticated policy/egress barrier, authoritative termination proof or client-generated acknowledgement bound to exact artifact digest/version/range.
- EventJournal AuthenticatedProducer is supplied model input, not cryptographic verification. Report format 1 lets nonzero integer exit override timeout/cancel/rejection/infrastructure/nonterminal status; keep format 1 until gated format-2 migration.
- Opaque-origin Worker acknowledgement proves supervisor called terminate() on its Worker and closed channel only, not native child exit or OS/renderer teardown. Not OD-12 proof.
- Dispatch/projection helpers were checked against contract; trusted caller owns authentication, persistence, sequence ordering and deduplication. No helper defect established.
- Mobile runner is simulation-only; static checker does not prove browser/device/accessibility/runtime/security behavior.

## Device, origin and naming
- Owner-reported Pyodios iPhone: app 1.1.0 Build 7, Pyodide 314.0.5, Python 3.14.2; Editor showed [Bridge/executePython] PythonError. Console probe NOT RUN; cause/worker topology UNKNOWN. Preserve matching summary.json; never rerun artifact-producing attempt.
- Pages preview last successful run #17 / 39433670146 was static simulation from main SHA 90cc378df1f7c7f1b5f5535c322eddcfbfb9b26c, not app runtime. PocketCode and portfolio Pages share one github.io origin. No secrets, tokens, private source or authority there; live headers/scripts/device context UNKNOWN.
- O-7: official Catrobat Pocket Code and POCO C++ naming/search collisions verified; Xiaomi POCO trademark scope UNKNOWN. No rename or PoCo publication pending direct clearance.

## 2026-12-03 CI log mirror closure
- **VERIFIED:** Issue #5 (CI log mirror, exact-head lane) closed as completed after inspecting the branch workflow, four historical bot-generated failure mirror comments, and exact-head Actions run #82 / 47030621343.
- **VERIFIED:** Run #82 checked out triggering SHA 018be711580cbdaafd7d340a8b020fa86288014e and asserted it equaled GITHUB_SHA; Python 3.12.16; full scripts suite 284/284; both `unittest` and `unittest-head` succeeded. The mirror step was correctly skipped because the suite passed.
- The branch HEAD at verification was 9e181394e703778d7a01a7458966d97ca6183eda, eight commits after the tested SHA. Compare confirmed those eight commits touched only AI_COLLAB documentation; the workflow file was unchanged. Do not describe the later docs-only HEAD as having its own CI run.
- The workflow failure path is exercised by the four historical issue comments (runs 44914272442, 46006585240, 46006763418 and 46006805176). Issue closure comment: 7398098705. No workflow edit was needed.

## 2026-12-04 Issue #1 owner decision preparation
- **VERIFIED (source review):** `AI_COLLAB/ISSUE1_OWNER_DECISION_PACKET_20261204.md` compares Pyodios/Pyodide, native CPython, future PocketCode local WASM/PWA, remote disposable execution, remote PC and static simulation. It explicitly separates backend-candidate proof, PocketCode product-host proof and arbitrary-untrusted-code safety proof.
- No winner or architecture selected. D-004 remains active; D-005 remains $0. The packet is preparation only, not authorization. Exact device/browser/app build, intended proof claim, already-installed $0 candidates and separately authorized finite actions remain owner decisions.
- Existing Pyodios artifact remains preserved; read-only saved-exception probe is not authorized until explicitly approved. No new tests or device actions were run.

## Next priorities
1. Issue #1 remains OPEN. Indexed evidence includes the owner-run packet, acceptance crosswalk, finite-suite matrix, host audit/gate map, owner decision packet and security evidence matrix. Pyodios has an owner-reported oracle-matching success artifact, but Editor showed PythonError; full run remains INCONCLUSIVE. Preserve it; do not rerun. Native app/build and actual PocketCode host remain unestablished. Security controls remain NOT RUN / UNKNOWN; candidate-specific scoring is BLOCKED until exact candidate/build and enforcement boundary are known.
2. No device action is authorized by preparation alone. Preserve D-005/D-006 $0; no runtime/provider/storage selection, public untrusted-code endpoint, installation, account, hosted workload or deployment.
3. Keep report-v2 migration gated; preserve format 1 and CASE-04 status. Resolve shared-origin threat boundary before sensitive persistence.

Evidence: VERIFIED / INFERRED / UNKNOWN / NOT RUN. Tests: PASS / FAIL / NOT RUN. Chat assertions are not proof.

## 2026-11-14 journal snapshot update
- JournalReceiptSnapshot now derives journal-global watermarks and conflict sequences scoped to exact effect/attempt. ResultReceiptStore.create_receipt consumes it, checks scope, rejects legacy scalar claims and fingerprints derived evidence. Added private seal and tests for matching scope, immutable successor evidence, rejection of caller-supplied values, mixed inputs and ordinary unsealed construction.
- Source/test commits: 9f0ade8, af0c770, 91c0d12, a4e27bb. Static review only; NOT RUN. Actions #63 associated with 9f0ade8 checked out pinned historical 319cffef, not the later code.
## 2026-11-15 research corrections
- Frozen dataclasses/module-private sentinels are not security boundaries; snapshot capture may lag later journal state; #63 was historical-checkout PASS, not current-source CI. Recovered stale checkpoint chain and removed escaped newline debris.
- PocketCode remains project name per owner decision in 10274bd. No workflow, adapter, provider, device, PR or canonical acceptance changes.

## 2026-11-21 exact-head CI triage
- Run #72 exact SHA 696d8cb failed unittest-head: 280 tests, one assertion in test_late_journal_conflict_creates_immutable_successor_receipt at test_result_receipts.py:143. Shared helper preloads 4 observations/3 accepted events; test expected (2,1,(2,)). VERIFIED log, INFERRED fixture mismatch. Large test file 45KB; no safe rewrite.
- **VERIFIED resolved:** Run #77 (46007181395) on exact SHA 208a9ee succeeded both jobs; unittest-head ran 280/280 tests (0.431s), Python 3.12.16 Ubuntu. Fix uses existing predecessor receipt. This closes that exact-head CI follow-up, not snapshot race or adapter evidence.
