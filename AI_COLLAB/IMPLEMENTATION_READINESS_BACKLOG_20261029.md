# PocketCode — Implementation Readiness Backlog

**Date:** 2026-10-29  
**Status:** Planning artifact only — SPECIFIED ONLY / NOT RUN.  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Authority:** This backlog orders work; it does not approve design decisions, freeze schemas, select infrastructure, authorize workloads, or change canonical acceptance.

## Objective

Convert the existing boundary research into a short dependency-ordered backlog so implementation can begin only where semantics are stable and the required proof boundary is available. Avoid writing a new implementation spec for every unresolved question.

## Current gate summary

| Gate | Current state | Can proceed now? | Closure evidence |
|---|---|---|---|
| G0 — owner semantics D-01..D-04 | OPEN | Review and decision preparation only | Explicit owner decisions recorded; canonical LOOP/CASE IDs and meanings preserved |
| G1 — boundary / policy / cost D-05 | BLOCKED | Contract review only | Selected boundary, explicit cost/account approval, enforceable policy-at-dispatch proof |
| G2 — pure contract helpers | NOT STARTED / NOT RUN | Design/test inventory may proceed; implementation needs authorization | Pinned source, schemas, reproducible unit tests, strict evidence labels |
| G3 — durable reservation and dispatch recovery | BLOCKED on store/provider semantics | No real implementation claim | Persistence concurrency/restart evidence plus provider-specific lookup/idempotency evidence |
| G4 — trusted evidence and report history | BLOCKED on identity decisions/store | Test design only | Authenticated scope binding, immutable events, atomic monotonic versions, restart/concurrency evidence |
| G5 — artifact publication/release | BLOCKED on store/API and owner semantics | Threat-model/test design only | Actual store/API/HTTP evidence for current auth, immutable bytes, integrity, limits and reconciliation |
| G6 — phone workflow | NOT RUN | UX/prototype planning only if clearly simulated | Supported-device acceptance; no misleading real-execution/download claims |
| G7 — canonical acceptance | NOT RUN | Test traceability only | LOOP-01..14 and CASE-01..16 results with pinned revisions and evidence-level labels |

## Work packages

### WP-00 — Independent design review
**State:** ChatGPT source-review pass recorded (Unit 121); no external reviewer responses or multi-review consensus. See [ChatGPT WP-00 implementation-readiness review](CHATGPT_WP00_IMPLEMENTATION_READINESS_REVIEW_20261207.md). This does not close the external reviewer lanes or authorize implementation.

- **Inputs:** `BOUNDARY_PROOF_LEVEL_REVIEW_CHECKLIST_20261029.md`, provider-neutral sketch, coordinator fake-adapter plan, owner register, D-06/D-07/D-08 checklists, cross-decision audit.
- **Actions:** Claude performs implementation-readiness review; Gemini performs independent adversarial audit. Use the copy-ready briefs in the checklist.
- **Output:** one finding per item with source path/section, concrete counterexample or missing proof, severity/gate affected, and whether it changes owner semantics.
- **Exit:** findings reconciled against pinned sources; disagreements and unproven claims remain explicit. No code changes required.
- **Stop:** do not treat a reviewer assertion as proof without checking it against source and evidence boundaries.

### WP-01 — Owner decision packet (D-01..D-04)
**State:** ChatGPT source-grounded packet delta audit recorded (Unit 122); all four owner decisions remain OPEN and continue to block dependent semantic/schema freeze. See [WP-01 D-01..D-04 decision packet delta audit](CHATGPT_WP01_D01_D04_DECISION_PACKET_DELTA_AUDIT_20261207.md). No owner response or approval is inferred.

Prepare a compact decision table, not a unilateral decision:
- D-01: verdict for trusted limit-caused termination vs collection-only cap vs display truncation.
- D-02: projection when provider fails without child exit evidence; preserve UNKNOWN exit.
- D-03: required output streams/artifacts per canonical case and acceptable partial collection.
- D-04: event identity scope, exact replay vs conflict, sequence collision behavior, immutable payload snapshot.

For each, show canonical wording, proposed default, counterexample, affected LOOP/CASE cases, and tests that distinguish alternatives. Unit 122 clarifies D-01 CASE-04 wording, D-03's missing case/output matrix and D-04's authenticated tenant/source and sequence boundary; these are audit findings, not decisions.

**Exit:** explicit owner-approved choice for each item, or a clearly marked unresolved choice with dependent tasks blocked. Never change canonical acceptance to fit a proposed implementation.

### WP-02 — Pure contract and reducer test inventory
**Dependency:** WP-01 must settle any semantics that affect expected verdict/event identity.  
**State:** Unit 123 completed the inventory; Unit 134 refreshed its source/test pins at current branch HEAD and classified remaining independent validation candidates versus owner/boundary blockers (CHATGPT_G2_CURRENT_HEAD_PURE_HELPER_READINESS_AUDIT_20261207.md). G2 implementation remains NOT STARTED / NOT AUTHORIZED; tests NOT RUN. The backlog permits inventory/design only until explicit implementation authorization.

- Strict boolean/integer/string validation; reject truthiness coercion and invalid caps.
- Canonical request/fingerprint determinism and schema-version binding.
- Scoped source-event replay, changed-content conflict, sequence-collision diagnostics.
- Deep immutable accepted-payload snapshot.
- Outcome/disposition/verdict/cleanup/collection/release projection separation.
- Runtime limit vs collection cap vs display truncation.
- Safe expiry-boundary and filename/path normalization helpers where still in scope.

**Exit evidence:** exact source revision, test command, test output, fixture IDs, and explicit UNIT TESTED label. Unit tests do not prove trust, durability, provider semantics, or HTTP behavior.

### WP-03 — Policy-at-dispatch barrier (D-05 / PBR-01..07 / PF-01..05)
**Dependency:** selected execution boundary and explicit cost/account approval.  
**State:** BLOCKED. WP-02 inventory completed (Unit 123); WP-03 source/evidence audit completed (Unit 124, CHATGPT_WP03_POLICY_AT_DISPATCH_AUDIT_20261207.md). No test execution or implementation authorization. Fake composition lacks required/applied policy revision binding; PBR/PF remain specification-only and COORD-06 is test design.

- Define where policy revision is bound atomically or conditionally to start; current fake composition does not do this.
- Define trusted evidence proving the applied policy for the specific attempt.
- Include a stale-revision race test and assert zero dispatch when the barrier fails.
- Separate request fingerprint evidence from applied-policy evidence.

**Exit:** actual boundary integration demonstrates the barrier under race/failure conditions. A fake ETag or a second policy read is not sufficient. Until then D-05 stays BLOCKED.

### WP-04 — Durable reservation and dispatch reconciliation (D-06 / DR-01..12)
**Dependency:** WP-01 identity semantics, selected store, selected provider semantics, WP-03 policy barrier.  
**State:** BLOCKED. Unit 125 source audit recorded in CHATGPT_WP04_DURABLE_RESERVATION_RECOVERY_AUDIT_20261207.md. Fake outbox/pure helper cover sequential model branches only; no tenant-scoped durable reservation, cross-process fencing, process restart, provider lookup/idempotency or tombstone proof. D-06 remains proposed/owner-review required. The 2026-11-20 timestamp-guard packet is stale against current source/tests; the active reconciliation branches reject missing/invalid observation times atomically.

- Reserve tenant-scoped idempotency key atomically with versioned semantic fingerprint.
- Persist dispatch intent before external start.
- Handle acknowledgement loss, process crash, lease expiry, duplicate concurrent request and provider lookup outage.
- Reconcile using the same reservation/job/attempt identity.
- Prohibit automatic redispatch when outcome is UNKNOWN.
- Specify provider token scope, retention, concurrent same-token behavior and authoritative “not created” evidence.

**Exit:** persistence tests prove uniqueness/restart behavior; provider integration proves actual lookup/idempotency semantics. Exactly-once execution is not claimed unless the selected provider contract supports it.

### WP-05 — Trusted evidence and durable report history (D-04/D-08 / COORD-04/05/11/12 / RH-01..14)
**Dependency:** WP-01 D-04, authenticated producer boundary, selected store.  
**State:** BLOCKED for durability claims. Unit 126 source audit: `CHATGPT_WP05_TRUSTED_EVIDENCE_REPORT_HISTORY_AUDIT_20261207.md`. Sequential in-memory event/receipt controls exist, but no authenticated ingress, tenant scope, durable history, concurrent atomic versions, restart recovery or cross-store publication proof. RH-01..14 remain NOT RUN; D-04/D-08 remain OPEN.

- Authenticate and bind tenant/job/attempt/source/policy before reduction.
- Deduplicate exact replay; preserve conflicting reuse as contradiction evidence.
- Commit immutable accepted events and evidence references.
- Allocate per-job report versions atomically and monotonically.
- Make append-operation identity distinct from event identity and report-version identity.
- Reconcile commit acknowledgement loss with the same append ID.
- Ensure late evidence creates a new version; never mutate issued history.

**Exit:** actual persistence integration covers concurrency, restart, lost acknowledgement and immutable-version retrieval. In-memory history is not durable evidence.

### WP-06 — Artifact publication and release (D-03/D-07 / AR-01..14)
**Dependency:** required-artifact decisions, report/evidence contract, selected artifact store and release API.  
**State:** BLOCKED for real release claims. Unit 127 source audit: `CHATGPT_WP06_ARTIFACT_PUBLICATION_RELEASE_AUDIT_20261207.md`. In-memory predicates cover digest/length, quarantine, receipt membership/supersession and caller-supplied authorization; the grant reference model adds sequential CAS/fencing/outbox behavior. No trusted tenant ownership/authentication, independent durable read-back, bounded HTTP/stream/range controls, race-safe revocation or client receipt proof. D-03/D-07/D-INT-05 remain OPEN; AR-01..14 storage/API/HTTP/device proof NOT RUN.

- Bind manifest to tenant/job/attempt, accepted evidence, immutable object version, digest and exact size.
- Define cross-store publication/reconciliation states and when availability can be exposed.
- Re-check current authorization, quarantine/lifecycle, scope and limits at release.
- Define authorization snapshot/lease/revocation behavior during transfer.
- Distinguish bytes sent, transfer completion and integrity verification.
- Test path/TOCTOU, object replacement, integrity mismatch, ranges/retries and partial transfer.

**Exit:** actual store/API/HTTP integration demonstrates safe bytes and honest transfer status. Execution PASS is not download authorization.

### WP-07 — Device workflow and canonical acceptance (G6/G7)
**Dependency:** integrated execution/report/release path; no hidden server guarantee inferred from UI.  
**State:** NOT RUN.

- Test reconnect/reconciliation, UNKNOWN/conflict/denied/quarantined/partial states, report copy, result history and download states on supported phones.
- Keep simulation clearly labeled and do not imply background clipboard monitoring or unsupported cross-app automation.
- Run LOOP-01..14 and CASE-01..16 with exact source/build/runtime versions and boundary-specific evidence.

**Exit:** all mandatory cases have evidence or are honestly NOT RUN/BLOCKED; no criterion weakened to accommodate implementation gaps.

## Critical sequencing and stop rules

1. WP-00 review can proceed now and in parallel; it does not approve a design.
2. WP-01 is required before freezing verdict or event-identity tests. Pure tests for already-settled validation helpers can be prepared separately but must not encode unresolved policy.
3. WP-03 is a hard prerequisite for real dispatch claims and WP-04.
4. WP-04 and WP-05 require actual persistence/provider evidence, not fake-only tests.
5. WP-06 requires current release-boundary and immutable-byte evidence; it cannot inherit trust from execution PASS.
6. WP-07 is last for end-to-end acceptance, though UX prototyping can be separately labeled as simulation.
7. If a provider/store/account/cost boundary is unavailable or not explicitly approved, record BLOCKED/NOT RUN. Do not create an account, launch a workload, enable billing, merge, deploy, or run Actions as a workaround.

## Compact reviewer reconciliation ledger

Use one row per finding; do not close a finding by paraphrasing it away.

| ID | Finding / counterexample | Source section | Canonical criterion(s) | Owner decision affected? | Required evidence boundary | Disposition |
|---|---|---|---|---|---|---|
| REV-001 | Awaiting independent review | Checklist §6 | Preserve all LOOP/CASE meanings | Unknown | Source reconciliation | OPEN |
| REV-002 | Awaiting independent review | Checklist §6 | LOOP-03/05/09/12; CASE-11/13/15/16 | Unknown | Depends on finding | OPEN |

Replace/add rows only when concrete reviewer output exists. Do not invent findings in advance.

## State and provenance

- This backlog is a planning artifact, not an implementation contract.
- D-01..D-04 remain owner-open; D-05 remains BLOCKED pending actual boundary proof; D-06..D-08 remain proposals.
- No provider, store or runtime selected.
- No tests or workloads run in this pass.
- Canonical acceptance on `main`, PR #2 and PR #3 remain untouched.
- No account, billing, merge, deployment or GitHub Actions operation performed.

## References

- [Boundary proof-level review checklist](BOUNDARY_PROOF_LEVEL_REVIEW_CHECKLIST_20261029.md)
- [Provider-neutral boundary contract sketch](PROVIDER_NEUTRAL_BOUNDARY_CONTRACT_SKETCH_20261029.md)
- [Coordinator/fake-adapter test plan](COORDINATOR_FAKE_ADAPTER_TEST_PLAN_20261029.md)
- [Owner decision register](OWNER_DECISION_REGISTER_20261029.md)
- [Cross-decision contradiction audit and gates](CROSS_DECISION_CONTRADICTION_AUDIT_AND_IMPLEMENTATION_GATES_20261029.md)
- [Canonical acceptance traceability](CANONICAL_ACCEPTANCE_TRACEABILITY_20261029.md)


## Owner decision packet pointer

The review-ready decision table and response template for D-01..D-04 are in [OWNER_DECISION_PACKET_D01_D04_20261029.md](OWNER_DECISION_PACKET_D01_D04_20261029.md). This packet frames choices and dependencies only; no checkbox is approved by its creation. Use it before freezing verdict, output-gate or event-identity schemas.


## Pure test inventory pointer

The detailed candidate suite and evidence ladder are in [PURE_CONTRACT_TEST_INVENTORY_20261029.md](PURE_CONTRACT_TEST_INVENTORY_20261029.md). It separates test properties that can be specified without D-01..D-04 from verdict/replay expectations blocked on owner decisions, and explicitly separates pure, fake-coordinator, persistence, provider, artifact/API/HTTP and device proof. It is test design only; NOT RUN.


## Pinned-test coverage reconciliation

The gap-only static comparison is [PURE_TEST_COVERAGE_GAP_AUDIT_20261029.md](PURE_TEST_COVERAGE_GAP_AUDIT_20261029.md). It re-fetched the exact PR #2/#3 helper and test blobs and distinguishes existing test-source coverage from missing fixtures. Top concrete candidates are malformed limit flags, strict output-budget cap types, whitespace-only fingerprint identity fields, nested event payload mutation, reserved Windows superscript filename aliases, tombstone re-add retention behavior and redaction boundary cases. Tests remain NOT RUN; source changes, if authorized, belong on their own PR branches—not this research branch.


## G-01..G-03 patch-ready specification

See [G01_G03_PATCH_READY_TEST_SPEC_20261029.md](G01_G03_PATCH_READY_TEST_SPEC_20261029.md) for the exact proposed test matrices and behavior choices for malformed limit flags, OutputBudget cap types, and whitespace-only fingerprint identity fields. It identifies which behavior requires a decision before assertions are written. Design only; no PR branch or source/test file was changed.


### G-01..G-03 behavior recommendation

See [G01_G03_RECOMMENDED_BEHAVIOR_AND_PROOF_GATES_20261029.md](G01_G03_RECOMMENDED_BEHAVIOR_AND_PROOF_GATES_20261029.md). Recommendation is validation-focused and intentionally preserves valid disposition semantics and existing fingerprint normalization. It is not an owner decision or patch authorization; tests remain NOT RUN.


### G-07/G-08 patch-ready follow-up

See [G07_G08_PATCH_READY_TEST_SPEC_20261029.md](G07_G08_PATCH_READY_TEST_SPEC_20261029.md) for bounded regression matrices and proposed tombstone semantics. This remains a design artifact, not implementation; owner approval is needed before changing PR #3.


### Consolidated owner decision and patch gate

Use [CONSOLIDATED_OWNER_DECISION_AND_PATCH_GATE_20261029.md](CONSOLIDATED_OWNER_DECISION_AND_PATCH_GATE_20261029.md) as the current compact owner-facing entry point for D-01..D-04 and G-01/G-02/G-03/G-07/G-08. It preserves the distinction between approving semantics and authorizing source edits, recommends splitting patches by concern, and lists required proof gates. It does not close decisions or authorize code changes.


Implementation-level clarifications are in [G01_G08_EDGE_CASES_AND_PATCH_REVIEW_NOTES_20261029.md](G01_G08_EDGE_CASES_AND_PATCH_REVIEW_NOTES_20261029.md), including G-01 validation precedence and G-08 expired-key reuse. Resolve the G-08 retention/reuse rule before implementing tombstone changes.


## WP-08 — Provider resource containment and teardown reconciliation (PC-EXT-02 / PC-EXT-04 / PC-EXT-08 / PC-EXT-09)

**Status:** BLOCKED. Research/test design only. No provider, runtime or account selected. Unit 129 source/readiness audit: [CHATGPT_WP08_RESOURCE_CONTAINMENT_TEARDOWN_AUDIT_20261207.md](CHATGPT_WP08_RESOURCE_CONTAINMENT_TEARDOWN_AUDIT_20261207.md); RES-01..10 and TDN-01..08 remain design-only, PC-EXT-02/04/08/09 NOT RUN. No gate closed.

**Dependencies:** Owner decisions D-01..D-04; a selected and approved provider/runtime; an approved resource budget and test environment; WP-03 policy barrier; trusted evidence identity model; durable reconciliation/report persistence under WP-05. A fake adapter alone is insufficient.

**Required scope:**
- Map every requested limit to the provider's effective hard enforcement mechanism. Distinguish memory/swap, CPU bandwidth/deadline, task count, disk capacity/per-file size/I/O throughput, output collection and display.
- Prove the worker/supervisor and any host-side VMM/log collector are outside the untrusted workload's kill domain and that a bounded workload cannot destabilize the worker, host or sibling attempts. Include worker-owned and VMM-owned stream/log buffer bounds, separate PID/process namespaces and filesystem/credential boundaries where applicable, and a concurrent second-attempt canary. For self-operated Firecracker, guest-controlled serial/log output must not create unbounded host memory or disk usage. Firecracker's serial token-bucket limiter is optional and defaults to absent/unrate-limited; if enabled, capture `uart.rate_limiter_dropped_bytes` and bound the VMM log sink independently.
- Bind resource telemetry to exact tenant/job/attempt/provider-resource identity. For cgroup v2, select hierarchical versus local counters from the actual subtree and mount options: memory.events normally includes descendants, memory.events.local does not, and memory_localevents changes the former behavior. Correlate limit-owner counters, victim membership, trusted termination evidence and observer health; no single OOM counter proves cause. Snapshot before cgroup removal.
- Persist create and delete intent before provider calls; treat lost create acknowledgements as potential orphans and accepted/ambiguous delete responses as unresolved; reconcile the same stable resource/operation identity with correct account/region scope and complete pagination until authoritative terminal destruction is observed. Test warm-sandbox reuse and cross-attempt resource ownership.
- Track process-tree empty, sandbox instance destroyed, control-plane identity/storage deleted, snapshots and attached resources released, and billing reconciled as separate observations. Pin the provider API/SDK generation and do not mix legacy/current lifecycle semantics (notably Cloudflare Sandbox SDK 0.x versus current Durable Object + Container model).
- Test crash/restart, lost create and delete acknowledgements, provider lookup outage/ambiguous 404, late or stale cleanup events, repeated delete, warm-sandbox child leakage, and poison-item isolation in the reconciliation queue.
- Prove cleanup eventually stops the provider resource; delayed invoice data is not a substitute for resource-state evidence.

**Exit evidence:** selected-provider contract/version pinned; bounded controlled tests with exact configuration and identity; authoritative enforcement and termination evidence; durable restart/reconciliation evidence; worker/sibling canaries remain healthy; cleanup terminal state observed; resource and billing states separately reconciled. Preserve NOT RUN when any prerequisite is absent.

**Hard stop:** no account creation, API key, workload, billing enablement, paid trial, provider call, host operation or implementation is authorized by this work package. Under the current $0 constraint it remains design-only.


### WP-08 — Claude challenge reconciliation (2026-11-01)

Claude's review attempt did not access the new research documents, so its response is recorded as adversarial input rather than a verdict on WP-08. The exact source reconciliation accepts these constraints:

- No canonical cleanup-confirmed case or resource-limit lifecycle status exists today. TDN/RES remain supplementary; no canonical meanings are remapped.
- CASE-07 output and CASE-14 output-file validation do not prove total disk quota, filesystem exhaustion, or I/O throughput.
- OOM/ENOSPC/per-file-size/PID/I/O events are preserved with the enforcement owner and observed child outcome. Whether a confirmed resource cap is a program/runtime failure or infrastructure failure remains an architecture/owner decision where D-01/D-02 do not settle it.
- memory.events.local is local-only and may undercount a job whose processes live in descendant cgroups. The default memory.events is hierarchical unless memory_localevents is enabled. Capture mount options and the actual tree; do not mix unrelated attempts at a parent; snapshot before removal. oom and oom_kill are distinct and neither alone establishes causation. Preserve OOM/timeout races as ambiguous unless trusted evidence resolves them.
- A lost create acknowledgement requires durable intent before the external call, scoped orphan discovery and pagination, and restart recovery. It cannot be demonstrated by a pure helper or fake adapter alone.
- Firecracker is a VMM/microVM building block; self-operation owns the surrounding host, jailer, networking, filesystem, supervisor and cleanup responsibilities.
- LOOP-14 still gates provider account/billing and potentially billable workload evidence. A fake cannot verify real charges or that billing ceased.

**WP-08 remains BLOCKED.** No provider, store, budget increase, implementation, local host operation or provider workload is approved. Required proof layers remain pure helper, fake adapter, persistence/restart, actual local cgroup enforcement where applicable, then selected-provider/runtime evidence.


### WP-08 — 2026-11-01 provider-generation and host-output additions

The WP-08 evidence scope now includes PC-EXT-08 (provider API generation and resource-scope reconciliation) and PC-EXT-09 (host-side VMM/log-sink containment). These are supplementary design cases, not canonical LOOP/CASE additions.

- Cloudflare's current `@cloudflare/sandbox` 1.0 Durable Object + Container model has a durable identity/storage layer separate from the instance. Container stop does not delete DO storage, snapshots or mounted R2 buckets. The legacy SDK 0.x `destroy()` documentation has a narrower sandbox-files/processes/sessions meaning. Pin generation and reconcile every resource class separately.
- Modal `create` is asynchronous; `detach()` only disconnects the client/connection resources; `terminate(wait=True)` waits for execution termination and returns an exit code. Persist create intent and distinguish connection teardown from execution and attached-resource release.
- Firecracker production guidance warns that guest-influenced serial output and log generation can cause unbounded host memory/storage use without bounded/rate-limited sinks. Include host logger and VMM paths, not only PocketCode stdout capture.
- `cgroup.events: populated=0` is scoped to the observed subtree and observation time. Prevent workload-controlled cgroup migration out of the subtree before treating it as process-tree emptiness evidence.

**Status remains BLOCKED / SPECIFIED ONLY / NOT RUN.** Units 130–133 produced source/decision audits only; the first executable profile remains owner-open. No runner implementation or browser/device/provider proof. Unit 129 audit: CHATGPT_WP08_RESOURCE_CONTAINMENT_TEARDOWN_AUDIT_20261207.md. No provider selection, budget change, account, workload, host test or implementation is approved.


## WP-09 — Browser-local execution boundary proof (Pyodide / iOS Safari)

**Status:** RESEARCH SPECIFIED; NOT IMPLEMENTED; NOT RUN. Candidate only. No runtime or framework selected. Unit 130 readiness audit: CHATGPT_WP09_BROWSER_EXECUTION_BOUNDARY_READINESS_AUDIT_20261207.md. Unit 131 protocol audit: CHATGPT_WP09_PRIVATE_MESSAGEPORT_PROTOCOL_CONSISTENCY_AUDIT_20261207.md; separates parent↔supervisor and supervisor↔worker channels and keeps default Worker messages untrusted. Unit 132 scope audit: CHATGPT_WP09_EXECUTION_TRUST_MODEL_SCOPE_AUDIT_20261207.md; submitted code/data remain untrusted, unrestricted arbitrary-code execution is an MVP non-goal, and the first executable profile remains owner-open. Unit 133 prepared CHATGPT_WP09_FIRST_EXECUTABLE_PROFILE_OWNER_DECISION_PACKET_20261207.md comparing A fixed/allowlisted task, B user-submitted convenience and D defer; C remains a distinct future OS/VM containment capability. Recommendation A is not an owner decision. No runner/worker/API/storage implementation or browser/device evidence found.

**Purpose:** Determine whether browser-local Python can support a narrowly scoped task without being mistaken for a hostile-code sandbox. Product scope explicitly excludes unrestricted arbitrary-code execution; user-submitted code/data remain untrusted. Unit 132 distinguishes fixed/allowlisted proof, user-submitted convenience and arbitrary hostile-code containment; first executable profile is still owner-open. This work package is separate from WP-08 hosted/provider resource containment. A browser worker is not a Linux process/cgroup boundary and cannot inherit WP-08's conclusions.

**Design candidate:** authenticated PocketCode app origin → sandboxed cross-origin iframe on a separate static-only execution origin → dedicated module worker running pinned Pyodide core. The execution origin must have no session cookies, credentials, private APIs, server functions, user-specific data or shared parent-domain cookie scope. The app sends only bounded inputs over a run-scoped MessageChannel. All worker output is untrusted and bounded.

**Required work:**
- Pin Pyodide release, core asset set, lockfile and all runtime digests. Do not use moving CDN/dev assets or allow arbitrary package installation.
- Prototype exact iframe and worker response CSP headers. The worker needs its own CSP response header. Allow only same-origin immutable runtime assets through connect-src; the execution origin must be static-only. Do not use CORS as an egress boundary. Pyodide 314.0.7's own test suite marks its restrictive-CSP test xfail on Safari because Safari does not support wasm-unsafe-eval. Do not add unsafe-eval without a separate proof that the complete Python-visible API cannot reach JavaScript eval/Function; if the target Safari cannot run Pyodide under the required CSP, record the browser path as blocked for this security posture.
- Test a separate registrable execution domain versus alternative opaque/per-run origin designs. Confirm cookie isolation, same-origin API absence, frame restrictions, worker creation, asset loading and iOS/PWA compatibility.
- Test Pyodide 314.0.7 jsglobals with a frozen null-prototype empty object, but do not treat it as sufficient. Exact 314.0.7 source automatically registers both js and pyodide_js; pyodide_js exposes FS, _module, _api and public API methods, and FS includes persistent backends such as IDBFS. Audit and remove/attenuate the entire Python-visible pyodide_js surface before untrusted code, including FS, internal module/API handles, package loaders, stream setters and JS-module registration. Prove pyodide.code.run_js cannot reach JavaScript eval when js globals are restricted. Check pyodide.http, pyodide.ffi, cached internal imports, re-import after sys.modules deletion, IDBFS/OPFS/IndexedDB/Cache Storage and every wrapper-exposed object. If any privileged path remains, fail the browser hardening gate.
- Use a fresh in-memory filesystem per run. Do not mount IDBFS/OPFS or register a service worker for the first proof. Establish whether browser caches and origin storage can create cross-run state.
- Specify two links: parent↔supervisor and separate supervisor↔worker bootstrap; neither port/sender/nonce reaches Python. Bind immutable run/attempt/worker generation, per-link sequence and message IDs; define legal transitions, terminal precedence, payload/rate/output bounds and reject stale, duplicate, reordered, malformed and forged messages. Post-clone limits cannot prevent all browser allocation.
- Test external fetch/XHR/WebSocket/EventSource, same-origin API access, app-origin access, nested workers, remote module imports, storage writes, message flooding, runtime tampering, iframe navigation and stale worker messages.
- Test worker cooperative interrupt and hard termination separately. Record stop request, termination invocation, terminal observation, output completeness, and resource recovery as separate facts. A lost page or missing message is UNKNOWN, not success.
- Measure input, output, runtime payload, cold/warm startup, memory pressure, CPU behavior and repeat-run stability. Do not claim hard per-run memory or CPU limits from browser behavior.
- Repeat the security/cancellation subset on exact supported iOS Safari and installed PWA versions. Keep device/browser/PWA results separate.

**Trusted bootstrap attenuation experiment:** pinned Pyodide 314.0.7 exposes unregisterJsModule and the Python import hook documents that unregistering does not clear an already imported module from sys.modules. A possible proof path is to keep the Pyodide API object in a trusted JS closure, unregister pyodide_js before dispatch, clear pyodide_js and pyodide_js.* from sys.modules, inspect the cached pyodide._package_loader.loadedPackages JS proxy and replace it with a Python-only snapshot or None, retain host FS/stream/port handles only in the wrapper, and run with empty jsglobals. Then test whether ordinary synchronous standard-library tasks still work and whether user code can re-register any privileged module through pyodide.ffi.register_js_module. Pyodide webloop and HTTP helpers import pyodide_js._api, so asyncio/network helpers may intentionally be unavailable in this first proof. This is a source-derived experiment, not an approved or verified mitigation. Safari's restrictive-CSP test is xfail in 314.0.7; do not add unsafe-eval unless the complete API attenuation and target-device behavior are independently proven.

**Canonical traceability:** browser proof informs LOOP-01, LOOP-02, LOOP-03, LOOP-05, LOOP-07, LOOP-08, LOOP-09, LOOP-10, LOOP-11 and LOOP-12, plus CASE-01..10, CASE-14 and CASE-15 where applicable. This is not a new acceptance mapping approval. BR-01..BR-12 are research test labels only and must not be promoted to canonical IDs or remapped without a formal crosswalk.

**Hard boundary:** if app credentials, private APIs, arbitrary Internet egress, unbounded message paths, persistent cross-run state, or false-success lifecycle paths remain reachable, the browser path may be considered only a limited local convenience for trusted/small tasks. It must not be described as a verified hostile-code sandbox. Browser worker termination and browser CSP do not establish a server-side trusted deadline, OS-enforced CPU quota, or hard memory ceiling.

**Dependencies:** static-only execution origin design; pinned Pyodide core asset set; exact supported iOS/Safari/PWA device; controlled external request sink; no provider/account/billing requirement. Device testing is BLOCKED until owner has device/test access and explicit test authorization.

**Exit evidence:** exact origin and response headers; cookie/API inventory; pinned runtime digests; observed JS capability tests; external request sink evidence; bounded message and output evidence; correct run/attempt rejection; cancellation/lifecycle evidence; repeat-run/storage evidence; exact device/browser versions; explicit residual limitations. A source review or mocked CSP assertion is not sufficient.

**Stop rules:** no product implementation, package installation, account creation, provider workload, budget change, Actions run, deployment, PR change or canonical acceptance change is authorized by this work package. Keep all results DOCUMENTED/SOURCE-COVERED/OBSERVED/VERIFIED according to the existing evidence labels. Under current phone-only constraints, design/research can proceed but physical iOS proof remains NOT RUN.
