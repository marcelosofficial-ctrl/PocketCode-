# WP-08 — Provider resource containment and teardown readiness audit

**Unit:** 129  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Disposition:** SOURCE-REVIEWED; WP-08 remains BLOCKED / SPECIFIED ONLY / NOT RUN. No provider, runtime, account, host, store or budget selected.

## Scope and source pins

This pass reconciles the active WP-08 backlog against the detailed resource/teardown research, canonical acceptance crosswalk, execution-evidence contract and owner decision register. It covers PC-EXT-02 (resource containment), PC-EXT-04 (teardown/orphan reconciliation), PC-EXT-08 (provider API generation/resource inventory) and PC-EXT-09 (host-side VMM/log-sink containment). RES-01..10 and TDN-01..08 are supplementary falsification labels, not canonical LOOP/CASE IDs.

Pinned sources:
- `AI_COLLAB/RESOURCE_CONTAINMENT_AND_TEARDOWN_EVIDENCE_REVIEW_20261101.md` — `edafc4eb0b9815d2f23bea8326ea98449d411b56`
- `AI_COLLAB/IMPLEMENTATION_READINESS_BACKLOG_20261029.md` — `d41b496106d2aeebed7534c8d6b47f5c999560f8`
- `AI_COLLAB/CANONICAL_ACCEPTANCE_TRACEABILITY_20261029.md` — `d236962b3a58b98e96fad22ef5c2c23a7a61d54b`
- `AI_COLLAB/EXECUTION_EVIDENCE_AND_RECOVERY_CONTRACT_20261106.md` — `4b8dbc58e5059fea7d44a654cbf07a22b9b9ccfe`
- `AI_COLLAB/OWNER_DECISION_REGISTER_20261029.md` — `e67b2659cf2d71ef77d8e4619c91143e71062470`
- Canonical `PRODUCT/EXECUTION_LOOP_ACCEPTANCE.md` is pinned by the crosswalk at `c6714c27db52b2962fe8d1c7e6a16829d46a8338`.

## Findings

### 1. Resource limits are distinct controls

The research correctly separates memory hard limits from swap, CPU bandwidth from wall-clock deadline, task count from process-tree termination, I/O throughput from total disk capacity, per-file size from aggregate workspace size, collector output from display truncation, and all of these from billing. A request payload or adapter echo does not prove the effective limit at the actual boundary.

For cgroup v2, evidence must identify the actual subtree, controller availability, mount options and attempt membership. `memory.events` may be hierarchical or local depending on `memory_localevents`; `memory.events.local` is local-only. A parent shared by multiple attempts can contaminate attribution. Snapshot counters before cgroup removal. `cgroup.events: populated=0` proves only that the observed subtree had no live processes at that observation; it does not prove VM/container, snapshot, volume, object store or other provider resource destruction.

### 2. Kill domain and host-side sinks are first-class

A bounded workload can still destabilize its supervisor if the supervisor, worker, VMM logger or output collector shares the workload's kill domain or accepts unbounded guest-influenced output. PC-EXT-09 correctly expands containment beyond PocketCode stdout/stderr: serial output, VMM stdout/stderr, log files, pipes, host buffers and sinks each need independent hard bounds. Firecracker's optional serial token-bucket limiter cannot be assumed present; if enabled, dropped-byte telemetry must be retained. A concurrent second-attempt canary and worker heartbeat are necessary collateral-damage observations, not substitutes for exact workload attribution.

The host must also prevent workload-controlled cgroup migration/delegation from escaping the observed subtree. Parent-process exit alone is not process-tree-empty evidence. A trusted observer outside the workload kill domain must establish descendant termination and preserve pre-removal counters.

### 3. Teardown is multidimensional and asynchronous

The research distinguishes delete intent, provider acceptance, in-progress destruction, terminal provider destruction, process-tree emptiness, independent resource release, unknown state and confirmed cleanup failure. These cannot collapse into a boolean. Lost acknowledgements, timeouts, lookup outage, ambiguous 404, eventual consistency and stale list/search results remain UNKNOWN/ORPHANED until an authoritative, correctly scoped read or event establishes the documented terminal state.

Persist stable tenant/job/attempt/resource and operation identity before the external call. Reconcile the same identity after restart; do not create a replacement sandbox to resolve an ambiguous delete. Late cleanup for attempt N must not close N+1. Poison items must not block unrelated cleanup. Provider resource destruction and billing/cost reconciliation are separate axes; delayed invoices neither prove liveness nor prove deletion.

### 4. Provider generation and resource inventory cannot be inferred

The source review correctly warns against mixing Cloudflare Sandbox SDK 0.x lifecycle semantics with the current 1.0 Durable Object + Container model. Current container stop does not itself delete Durable Object storage, snapshots or mounted buckets; each has its own lifecycle. Modal client detach is not execution termination, and termination is not proof that attached resources are released. Daytona v0 and v2 lifecycle semantics differ, with v2 documentation marked alpha in the reviewed research. Firecracker is an operator-owned building block, not a managed execution service.

These are documented vendor/kernel claims only, not independent verification. Any future capability record must pin API/SDK generation, endpoint/operation, account/project/region, identity scope, consistency model, terminal-state semantics, attached-resource classes, retention, pricing and authoritative lookup behavior. No candidate currently passes the $0/owner-approval gate.

### 5. Existing evidence is design, not execution

The repository contains a detailed proposed matrix (RES-01..10; TDN-01..08), canonical crosswalk and safety stop rules. This is useful source-level test design. It does not show a selected provider, actual cgroup tree, effective limits, supervisor topology, independent canary, provider resource identity, durable intent, crash/restart recovery, authoritative terminal reads, cleanup telemetry or invoice reconciliation. No matching WP-08 implementation/test suite or run record was identified in the inspected tree. The research itself labels the work NOT RUN.

## Canonical traceability and evidence classes

- **LOOP-12** is the primary containment/security criterion: disposable constrained boundary, externally enforced limits and denied egress. Documentation, UI or a mock cannot pass it.
- **LOOP-05 / CASE-04 / CASE-05 / CASE-06** require trusted timeout, cancellation and infrastructure-failure evidence; cleanup remains separate from execution outcome.
- **LOOP-07 / CASE-07** require bounded diagnostics and separation of runtime termination, collector cap and display truncation.
- **CASE-11 / CASE-13 / CASE-16** require same-attempt recovery, no blind redispatch and correct identity under out-of-order completion/late cleanup.
- **LOOP-14** gates account, billing and workload activity; current $0 constraint is a hard stop.
- **CASE-15** requires actual enforced egress denial and secret separation, not merely a configuration request.
- **LOOP-02** requires honest lifecycle presentation; accepted delete request is not terminal cleanup.

Evidence classification:
- **DOCUMENTED:** kernel/provider lifecycle and pricing statements in the research.
- **SOURCE-COVERED:** proposed RES/TDN cases, stop rules and state distinctions in repository documents.
- **OBSERVED:** no WP-08 host/provider observations recorded.
- **VERIFIED:** no WP-08 containment or teardown test verified.
- **NOT RUN / BLOCKED:** actual limit enforcement, kill-domain, sibling-canary, cgroup attribution, provider delete, orphan recovery, attached-resource release, billing and crash/restart tests.

## Gaps before any real test

1. Resolve D-01..D-04 and D-05..D-06 dependencies; bind trusted tenant/job/attempt/resource and applied-policy identity before dispatch/cleanup claims.
2. Require explicit owner approval for provider/runtime, account, exact $0 budget, test environment and bounded workload. No implicit free-tier or trial assumption.
3. Produce a version-pinned provider contract with exact resource inventory and authoritative lookup/consistency semantics; distinguish resource classes and billing.
4. Define per-limit effective configuration and telemetry source, hierarchy/mount topology, attribution and snapshot timing; include supervisor, VMM/logger and sibling health.
5. Specify durable create/delete intent, stable operation identity, retry/backoff, pagination/scope, ambiguous-404 handling, terminal states, poison-item isolation and restart recovery.
6. Only after authorization, run calibrated bounded cases with hard watchdogs and stop conditions. Capture exact source/build/configuration, account/region/resource identity, raw counters, provider reads/events, worker/sibling canaries, cleanup state and cost reconciliation. No fork bombs, unbounded allocation, disk fill or uncontrolled network tests.
7. Keep model/fake, persistence/restart, local cgroup/host, provider integration and billing evidence as separate lanes. No layer inherits a pass from the previous one.

## Disposition

Unit 129 completes the source/readiness audit only. WP-08 remains **BLOCKED / SPECIFIED ONLY / NOT RUN**; PC-EXT-02/04/08/09 are not closed. D-01..D-06 and the $0/owner-approval gates remain in force. No code/tests, CI, account, provider call, workload, host operation, deployment, spend or canonical acceptance change occurred. Next: Unit 130, WP-09 browser-local execution boundary research audit; keep separate from hosted containment and do not implement or run Pyodide without its explicit gates.
