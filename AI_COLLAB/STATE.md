# STATE: PocketCode

Updated: 2026-12-10 after Unit 208. Current facts; see INDEX.md for sources/history.

## Current gates (Units 133–207)
- WP-09 profile A/B/D remains owner-open; C requires a separately approved external OS/VM boundary. See CHATGPT_WP09_FIRST_EXECUTABLE_PROFILE_OWNER_DECISION_PACKET_20261207.md.
- G2: Units 134–208 helper/checker audits; M135–M207 owner-gated. U183–187 cover report/coordinator/outbox; U188–191 cover navigation/resource egress; U192 reconciles report_fields tests; U193 audits receipt replay; U194–208 cover browser write/share/messaging, markup egress, worker-constructor syntax, StorageManager persistence, CSSOM, constructable stylesheets, indirect invocation and static module imports. No G2 edits/runs; tests NOT RUN; implementation unauthorized. Report flags, duration, manifest schema/canonicalization and expiry OPEN; D-01..D-04, WP-08/WP-09 BLOCKED.

## Product and hard constraints
- Phone-first, provider-neutral AI workflow/control plane. MVP candidate: explicit paste/import -> bounded execution -> truthful evidence/artifacts -> copyable report -> corrected rerun as a distinct attempt.
- $0 only (D-005/D-006). No paid API/provider/host/workload, Apple Developer Program, TestFlight or App Store.
- No runtime/provider/database/transport/storage/new host selected. GitHub Pages is an owner-approved no-spend preview only.
- Explicit user paste/import; no clipboard polling, overlays or automatic capture. Untrusted code needs disposable, externally constrained execution; stock Pyodide/WASM is trusted-light-task only.
- Preserve CommandId, EffectId, DispatchAttemptId, ExecutionId, ObservationSequence, ResultReceiptId/revision and PublicationAttemptId. Unknown/degraded evidence never becomes PASS/FAIL by inference.
- Preserve LOOP-01..14, CASE-01..16, all D-IDs and OD-01..13. PocketCode and RevDev remain separate. PR #2/#3/#4 owner-controlled and untouched. No secrets/private data in this public repo.

## Repository and CI
- Repo marcelosofficial-ctrl/PocketCode-; active branch pocketcode-ai-workflow-director-research-2026-10-28. Always fetch live HEAD and latest five commits.
- Historical grant-model run #82 / 47030621343 passed 284 tests at pinned SHA 018be711580cbdaafd7d340a8b020fa86288014e. Runs #59/#63/#77 are pinned-SHA history only; none verifies the current audit head or proves adapter/device/CASE acceptance. Current-tree tests NOT RUN.

## Accepted decisions and gates
- D-001 unified PC/phone direction with separate project boundaries; D-002 GitHub as durable source; D-003 no secrets in public repo; D-004 validate before stack commitment; D-005/D-006 $0.
- OD-01..OD-13 adopted 2026-11-11. No live/incremental artifact streaming in MVP; bounded download/share only after full staging, integrity verification and fresh authorization.
- P39 product-policy gate CLEARED by owner delegation; P39 implementation/adapter conformance gate CLOSED. Owner separately authorized bounded model-only journal/receipt source and test slice. No provider calls, device tests, deployment, DNS/settings, PR changes, adapter work or infrastructure selection authorized.
- CASE-04 remains INCOMPLETE / timed_out. Model PASS never closes adapter or canonical CASE acceptance.

## Current known gaps (model/design evidence, not production proof)

### 2026-12-07 WP-05/WP-06 audits
- U126/U127: journal, receipt, artifact and release models are sequential/in-memory only; trusted tenant/auth, durable history/read-back, HTTP/stream controls and client receipt remain unproven. D-03/D-04/D-07/D-08/D-INT-05 OPEN; RH/AR suites NOT RUN.
- WP-09 Units 130–132: static preview only; no runner/worker/API/persistence implementation. Unit 131 separates parent↔supervisor and supervisor↔worker channels; default Worker messages are untrusted. Unit 132 confirms submitted code/data remain untrusted, unrestricted arbitrary-code execution is an MVP non-goal, and the first executable profile remains owner-open (fixed task recommended for proof only). Port reachability, capability graph, state/sequence, crash/queue races and termination remain unproven. Pyodide 314.0.5/314.0.7 are separate version evidence; stock Pyodide is not a hostile-code sandbox. BLOCKED / NOT IMPLEMENTED / NOT RUN.
- WP-08 Unit 129: WP-08 resource-limit, teardown and orphan-recovery design audit only. RES/TDN labels are not host evidence; PC-EXT-02/04/08/09 remain BLOCKED; $0/owner gate unchanged.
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

## 2026-12-10 G2 current status
- Units 134–207 refreshed exact-head helper/checker coverage. M135–M207 remain owner-gated; no G2 source/test edits or test/CI runs. Issue #1 OPEN.
- U159–164: manifest public-view, seed-head identity, consumer identity, release-operation allowlist, bytearray snapshot and report check-list boundaries.
- U165–167: retained collection-view gaps in release grants/events, EventJournal events/conflicts, and FakeOutboxStore.records. Each exposes fresh tuples of frozen records; proposals test retained-view stability.
- U168: advance_receipt_head() validation matrix proposal; exact pins in its audit. No edits/runs.
- U169–170: FakeOutboxStore acknowledgement lease/time validation and release-transfer digest malformed-input/no-mutation coverage; exact pins and owner-gated proposals are in their individual audits.

## G2 audit coverage through Unit 207

U174–187 covered checker indirect mutation, exact-boolean dispatch gates, scalar validation, projection/report/publication policy, coordinator observation leases and outbox terminal transitions. U188–191 covered navigation, form submission, declarative navigation and static external-resource loading. U192 reconciled the pre-existing report_fields test suite; U193 audited receipt-manifest digest validation/replay. U194–203 audited File System Access writes, Web Share, cross-context messaging, computed/aliased APIs, inline event-handler attributes, iframe srcdoc, hyperlink ping, worker constructors and StorageManager persistence.

U204–206: dynamic DOM resource sinks, CSSOM mutation and constructable stylesheet adoption are documented in their individual audits; M204–M206 remain owner-gated, with no G2 edits/runs.

## Historical journal/research corrections
- Journal snapshots are scoped in-memory evidence, not durable or security boundaries; snapshot capture may lag later journal state. Historical Actions #63 checked pinned 319cffef, not current source.
- PocketCode remains the owner-selected project name (10274bd); no adapter/provider/device/PR or canonical acceptance follows from that decision.

## Owner research authorization
- Public web searches are pre-authorized whenever useful; no repeat permission request. This does not authorize spending, account creation, provider workloads, external submissions or private-data disclosure. Repository reads/writes remain GitHub-connector work.




## Unit 204 — dynamic DOM resource-loading audit

Exact pins: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946; SECURITY e4009c48bd474b1106e253ea25f1f2fb769f3d7a. M204-01 remains owner-gated. No source/test edits or runs.

## Unit 205 — CSSOM resource-mutation audit

Exact pins: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946; SECURITY e4009c48bd474b1106e253ea25f1f2fb769f3d7a. Direct CSSOM `insertRule()` and CSSStyleDeclaration resource-bearing writes are not guarded; no CSSOM usage exists in the current preview and no focused CSSOM fixture exists in 252 tests. M205-01 remains owner-gated. No edits/runs.

## Unit 206 — constructable stylesheet adoption audit

Exact pins: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946; SECURITY e4009c48bd474b1106e253ea25f1f2fb769f3d7a. Checker has no direct guard for CSSStyleSheet construction, replace()/replaceSync(), or document/shadow-root adoptedStyleSheets. Current preview and 252 focused test methods have no such API/fixture. M206-01 remains owner-gated; no edits/runs.

## Unit 207 — indirect forbidden-API invocation audit

Audit: CHATGPT_G2_MOBILE_PREVIEW_INDIRECT_API_INVOCATION_AUDIT_20261210.md. Exact pins unchanged: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946; SECURITY e4009c48bd474b1106e253ea25f1f2fb769f3d7a. Direct invocation regexes do not cover forbidden API references invoked through .call(), .apply() or Reflect.apply(). No fixture/use in the 252-method suite/current preview. M207-01 remains owner-gated; no edits/runs. Next U208.


## Unit 208 — static module-import audit

Audit: CHATGPT_G2_MOBILE_PREVIEW_STATIC_MODULE_IMPORT_AUDIT_20261210.md. Exact pins unchanged: checker c001976cca4e243d762e4fc3274d3f0cc6556890; tests 47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6; preview ea4715d92c53825e835a54dda21828206e8f2946; SECURITY e4009c48bd474b1106e253ea25f1f2fb769f3d7a. Dynamic import() is guarded, but static import-from, side-effect import and re-export-from declarations in inline module scripts are not. No module script/fixture in current preview/tests; dynamic-import fixture exists. M208-01 owner-gated; no edits/runs. Next U209.


U208: alternate clipboard-write audit CHATGPT_G2_MOBILE_PREVIEW_ALTERNATE_CLIPBOARD_WRITE_AUDIT_20261210.md; Clipboard.write()/execCommand guards absent, preview unused; M208-01 gated; next U209.
