# WP-09 — Private MessagePort protocol consistency audit

**Unit:** 131 | **Date:** 2026-12-07  
**Branch:** pocketcode-ai-workflow-director-research-2026-10-28  
**Disposition:** SOURCE-ONLY REVIEW. WP-09 remains BLOCKED / SPECIFIED ONLY / NOT IMPLEMENTED / NOT RUN. No implementation, runtime/origin selection, browser/device test, build, deployment, provider action or spend.

## Executive finding

The opaque-origin v1 protocol and Pyodide 314.0.5 worker-channel red-team are compatible only when composed as **two distinct trust links**: (1) parent application ↔ opaque-origin trusted supervisor; (2) trusted supervisor ↔ Pyodide worker bootstrap. The parent-facing port must never be transferred to the guest worker. The worker-facing result capability must remain in trusted bootstrap closure state and never become reachable by Python through globals, FFI, callbacks or wrapper objects. Existing documents describe these links separately but do not fully define their composition, state machine or proof boundary.

A private MessagePort is a capability-isolation measure, not cryptographic authentication, a separate JS realm, a process boundary or proof of correct execution. It prevents forged default Worker messages from directly settling the parent attempt only if the parent ignores that channel and accepts terminal observations exclusively from the trusted supervisor port. It does not prove the guest cannot tamper with bootstrap/runtime state.

## Exact source pins reviewed

- Opaque-origin protocol v1: `AI_COLLAB/OPAQUE_ORIGIN_EXECUTION_PROTOCOL_20261112.md` — `5da14f00e2471e3f3fd77482ec9e6dd0b885319e`.
- Pyodide worker-channel red-team (314.0.5): `AI_COLLAB/PYODIDE_WORKER_CONTROL_CHANNEL_REDTEAM_20261110.md` — `47f79e09cfb93146a2935041438c1f9ad7473043`.
- Pyodide 314.0.7 capability audit: `AI_COLLAB/PYODIDE_314_0_7_CAPABILITY_ATTENUATION_AUDIT_20261103.md` — `d799cb4adcc08bfe3548921ae021ab58feae3f20`.
- Unit 130 boundary readiness audit: `AI_COLLAB/CHATGPT_WP09_BROWSER_EXECUTION_BOUNDARY_READINESS_AUDIT_20261207.md` — `99951f5d99963772b221904a2088d4dc7d147fd7`.
- Canonical acceptance: `PRODUCT/EXECUTION_LOOP_ACCEPTANCE.md` — `c6714c27db52b2962fe8d1c7e6a16829d46a8338`.
- Boundary/durability research: `AI_COLLAB/EXECUTION_BOUNDARY_DURABILITY_AND_EVIDENCE_RESEARCH_20261109.md` — `5574a3b52f262f1a08bfd7caeed811ee7bbf5074`.
- Artifact recovery contract: `AI_COLLAB/BROWSER_ARTIFACT_STORAGE_RECOVERY_CONTRACT_20261112.md` — `7608c8115f0fe2005eb96e72f247fda7977a7818`.

## Findings

### 1. Two channels, three roles

The opaque-origin contract has the parent create a MessageChannel and transfer one port to the exact iframe WindowProxy during the narrowly scoped wildcard INIT. The 314.0.5 red-team separately proposes a parent↔worker private channel captured by worker bootstrap. These are not interchangeable.

The coherent candidate composition is:
- **Parent ↔ supervisor:** existing opaque-origin INIT/control port; only parent and trusted iframe supervisor hold its ends.
- **Supervisor ↔ worker bootstrap:** a separate per-attempt channel owned by trusted supervisor code; worker bootstrap retains its end in a lexical closure before Python starts.
- **Guest Python:** receives neither port, sender function, nonce/control secret nor reference-bearing callback/object. Worker default messages and guest output remain untrusted.

The parent must never transfer its supervisor port to Pyodide. If the worker bootstrap is also treated as the supervisor, the roles collapse and the parent port becomes a guest-reachability risk. This is a design clarification, not a selected topology.

### 2. Default Worker messages are not terminal evidence

The 314.0.5 red-team's conditional spoofing path is supported by its pinned sources: `import js` exposes worker globals; the Pyodide example uses `self.postMessage`; and the Worker global sends messages to the parent. If guest Python shares that global, `js.self.postMessage(...)` can attempt wrapper-shaped messages. Schema, sequence, size and correlation checks cannot authenticate a message when the guest can supply the same values.

Default Worker `message`, `messageerror` and `error` events may inform bounded diagnostics/fault handling, but must never independently create PASS, FAIL, timed_out, cancelled, artifact publication or receipt completion. Parent accepts control/lifecycle messages only from the current supervisor port. Supervisor treats worker output as untrusted task data, not process-exit proof.

A MessagePort is an object capability: anyone with a reference can use it. A nonce echoed by a guest is not authentication if exposed to Python. Keep attempt binding, nonce and control sender in trusted closures; never pass them through Python globals, registered JS modules, stream/error callbacks, task arguments or result objects.

### 3. Keep 314.0.5 and 314.0.7 evidence separate

The 314.0.5 red-team establishes documented JS-global access, default Worker messaging and lack of native subprocess/threading semantics. The independent 314.0.7 source audit finds bootstrap registration of both `js` and `pyodide_js`; public `FS`, `_module`, `_api`; unregister not clearing already-imported `sys.modules`; a cached package-loader JS proxy; FFI module-registration helpers; and `pyodide.code.run_js()` wrapping `js.eval`.

These later findings increase the burden of proving that private sender references are unreachable, but do **not** prove that a MessagePort is exposed or that the 314.0.5 spoofing path exists in PocketCode. Actual PocketCode topology/build remains UNKNOWN; no installed app was inspected.

### 4. Closure capture is necessary, not sufficient

Capture the port and bound sender before guest execution; never resolve a mutable global sender after guest start. Still missing are complete reference-path inventory and adversarial proof across Python globals, FFI, registered modules, streams, callbacks, exception hooks, package helpers, proxies and wrapper objects. Test replacement of `self.postMessage`, `MessagePort.prototype.postMessage`, timers, globals and runtime methods; guest `self.close()`; worker crash; parent navigation; and forged default-channel messages even when identifiers are known.

A lexical closure is not exposed merely because it shares a realm, but any reference handed across the boundary defeats capability separation. Shared-realm mutation may corrupt execution even if the port stays hidden. No exploit or mitigation has been run or proven.

### 5. Envelope/state-machine gaps

Protocol v1 defines protocol, nonce, execution instance, ExecutionId, CommandId, DispatchAttemptId, per-direction sequence, message ID, kind and strict payload. It does not fully define mapping across two channels or legal transitions. Before implementation specify:
- separate sequence counters/message-ID namespaces for each channel and direction;
- immutable frame/worker generation and one parent-owned attempt tuple;
- legal INIT → READY → EXECUTE → STARTED → terminal → SHUTDOWN transitions, including CANCEL/FAULT/crash/navigation;
- exactly one terminal winner and rejection of duplicate, replayed, reordered, stale, cross-attempt, wrong-direction and post-terminal messages;
- bounds for schema depth, strings, message count/rate, logs, output bytes and file count, plus overflow disposition.

Structured-clone data is materialized before the listener validates it. Post-receipt size/depth checks cannot prevent all browser allocation pressure; no hard memory ceiling follows from message caps.

### 6. Termination and finalization are separate

The protocol correctly defines CANCEL_ACK narrowly as `worker_termination_action_acknowledged`: supervisor invoked `terminate()` on its exact Worker and closed its channel. It is not native child wait status, renderer/OS teardown, process-tree emptiness, durable receipt commit or proof every side effect stopped. SHUTDOWN_ACK is supervisor-local teardown. FINISHED is a task/runner observation, not authenticated child exit.

Define normal completion and cancellation as mutually exclusive terminal branches; specify queue drain/discard and the race where a terminal message is queued but worker termination occurs before supervisor receipt. Late FINISHED must not override accepted cancellation/timeout; CANCEL_ACK must not manufacture a program result. Parent navigation, page suspension, worker crash, closed port or missing acknowledgement stays UNKNOWN/INCOMPLETE. Removing the iframe is not proof of worker death.

iOS suspension/throttled timers make browser deadlines best-effort while the parent is alive. CASE-04 requires trusted timeout control evidence; if supervisor cannot run/report, preserve UNKNOWN/INCOMPLETE rather than inventing `timed_out`.

## Canonical traceability

- **LOOP-03/04:** only trusted supervisor observations may support runner completion/failure; guest strings, exit claims and default Worker messages are not terminal evidence.
- **LOOP-05 / CASE-04 / CASE-05 / CASE-06:** timeout, cancellation, crash or missing evidence remains INCOMPLETE/UNKNOWN absent same-attempt trusted control evidence. CASE-04 remains INCOMPLETE / timed_out in current project state.
- **LOOP-07:** bounded final logs/diagnostics with explicit truncation/degradation.
- **LOOP-10 / CASE-14:** output remains quarantined until parent-side byte/length/digest/path validation and separate release authorization; FINISHED is not release.
- **LOOP-12 / CASE-15:** channel separation does not establish origin isolation, no-egress, secret separation, resource quotas or hostile-code containment.
- **LOOP-14:** $0 gate unchanged; no runtime/provider/account/workload/spend authorized.
- **CASE-16:** events/artifacts remain bound to correct run/attempt despite out-of-order completion.

PYO-CTRL-01..10 remain supplementary research labels, not canonical CASE IDs. No LOOP/CASE/D/OD mapping changed.

## Required next proof sequence

1. Review the two-channel trust graph and exact port owners.
2. Specify per-link schemas, state transitions, sequence rules, bounds and terminal precedence.
3. Pin the actual Pyodide build and inventory every Python-visible JS capability/reference.
4. Prepare synthetic forged-message, port-leakage, callback/prototype mutation, replay/reorder, worker-close/crash, queued-terminal race and page-suspension tests.
5. Keep normal completion, timeout, cancellation, receipt persistence and artifact disposition separate.
6. Only after explicit authorization, run exact supported browser/device builds with controlled no-egress sink and CSP/header evidence. Do not add `unsafe-eval` to bypass Safari incompatibility.

**Final status:** source review only; two-channel composition is a design clarification, not a verified mitigation. WP-09 remains BLOCKED / NOT IMPLEMENTED / NOT RUN. Issue #1 remains OPEN with seven unchecked criteria.
