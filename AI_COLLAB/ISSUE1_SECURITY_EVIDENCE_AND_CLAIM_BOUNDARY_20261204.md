# Issue #1 — security evidence and claim-boundary matrix

**Date:** 2026-12-04  
**Status:** Desk-only acceptance refinement. No implementation, test execution, device action, runtime/provider selection, account, spend or deployment.  
**Purpose:** Convert the existing security requirements into evidence that can actually support or reject a claim, without treating design text, UI behavior or a third-party interpreter as a security test.

## Decision summary

Issue #1's security checkbox is not one test. It is a collection of independent controls: isolation, resource enforcement, egress, secret separation, authorization, file safety, retention/cleanup, redaction and operational review. A candidate passes only the controls that have evidence from the enforcement boundary itself.

A successful harmless Python script proves neither isolation nor resource limits. A browser/WASM runtime is not automatically a disposable security boundary. A UI timeout is not proof of process termination. A regex redaction demonstration is not proof that credentials never entered the worker. A clean second workspace is not proof of cross-user isolation unless the identity and storage boundary are also evidenced.

**Current decision:** No candidate has security proof. The current PocketCode branch has no executable host; Pyodios' prior success artifact is preserved but does not establish these controls. All controls below remain **NOT RUN / UNKNOWN** unless a specific prior source proves otherwise.

## Source-pinned basis

| Source | Exact blob | What it establishes |
|---|---|---|
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | Baseline requirements for disposable execution, unprivileged identity, server-side quotas, default-deny egress, secret separation, access control, file validation, retention, redaction, patching and launch review. |
| `PRODUCT/EXECUTION_LOOP_ACCEPTANCE.md` | `c6714c27db52b2962fe8d1c7e6a16829d46a8338` | LOOP-12 and CASE-04/05/07/08/14/15 define isolation, timeout, cancellation, output limits, unsafe paths, egress and secret cases. |
| `PRODUCT/EXECUTION_CONTRACT.md` | `128a00a9b2a335514814cab76fb5781fe8f9f858` | Proposed authoritative lifecycle, server-applied limits, idempotency, cancellation, file-safety, egress and report rules; explicitly not implemented. |
| `ARCHITECTURE.md` | `69d5874f162ecada32edb9c2c02f93a512bcaf9a` | Remote and local/browser candidates are conceptual; WebAssembly alone is not proof of complete sandboxing. |
| `PRODUCT/FIRST_RUN_WORKFLOW.md` | `213fc452c1af824c130c46fc5ef397287eca7253` | Phone-first flow and required file, execution, interruption and privacy behavior. |
| `DECISIONS.md` | `e63743a03a162d1eb350645fc9debb300fd0f163` | D-004 keeps stack selection open; D-005 keeps spend at $0. |

## Control-to-evidence matrix

| Control | Enforcement point that must own it | Minimum evidence before claiming it | Insufficient evidence / status |
|---|---|---|---|
| Disposable isolation | Separate execution boundary, not submitted code or UI | Architecture/topology review plus controlled two-run separation evidence and documented teardown boundary | Different project names, a browser tab, WASM label or a successful run. **NOT RUN** |
| Unprivileged execution | OS/runtime sandbox identity | Effective identity/capability evidence from inside the actual execution boundary; no privileged mounts/capabilities | App UI role or a design statement. **NOT RUN** |
| Time/CPU/memory/process/disk limits | Trusted supervisor/provider/OS boundary outside user code | Configured ceilings plus authoritative measurements/termination records from controlled boundary tests | Script timers, cooperative checks, browser timeout or self-reported resource usage. **NOT RUN** |
| Output and file quotas | Host/coordinator and storage boundary | Enforced input/output byte, file-count and expansion limits; explicit truncation/rejection evidence and bounded report | UI truncation after unbounded collection or file list alone. **NOT RUN** |
| Default-deny egress | Network policy outside submitted process | Policy configuration and controlled, authorized network-policy evidence showing denied-by-default behavior, including internal/metadata protections | Missing network library, proxy variables, or one failed URL. **NOT RUN** |
| Secret separation | Control-plane secret store and worker launch boundary | Inventory of injected environment/config plus evidence that synthetic canaries and real credentials are not present in execution environment; real secrets must never be used as test values | Regex redaction after output, hidden UI fields or absence of a known string in one report. **NOT RUN** |
| Authentication/authorization | API/coordinator/storage boundary | Distinct synthetic principals; positive owner access and negative cross-owner read/cancel/download evidence | Client-supplied user ID, unguessable URL or UI-hidden controls. **NOT RUN** |
| Input/archive safety | Ingress validator before workspace creation | Exact validation outcomes for bounded names/sizes/counts; archive extraction disabled until its own policy exists | Sanitizing only the displayed filename or checking after extraction. **NOT RUN** |
| Artifact ownership/release | Artifact manifest, authorization and immutable-byte boundary | Exact attempt binding, safe object identity, digest/size/type/path checks, owner-scoped retrieval and fresh release authorization | Successful execution, in-app file listing or a guessed download URL. **NOT RUN** |
| Cleanup/retention | Supervisor plus durable storage lifecycle | Documented retention clock, observable deletion/expiry, cleanup result and residual-resource accounting | Worker says “done,” UI removes a row, or workspace is no longer visible. **NOT RUN** |
| Report/log privacy | Report builder and operational logging boundary | Synthetic secret canary tests, bounded output, provenance labels, explicit truncation and review of operational logs | Regex-only redaction or a single copied report. **NOT RUN** |
| Patch/runtime provenance | Build/release process | Pinned runtime/image identity, patch/update policy and evidence of deployed version | “Latest” tag or vendor marketing claim. **NOT RUN** |
| Operational response | Service owner/operations | Named review owner, incident/reporting path, monitoring scope and documented response procedure before public launch | A security checklist checked off in a document. **NOT RUN** |

## Safe proof sequencing

This sequence is a planning rubric, not authorization to run anything.

1. **C0 — identify the boundary.** Record whether the candidate is local app, browser/WASM, remote host or remote disposable service. Name the actual enforcement components and trust boundaries. If the candidate cannot identify an enforcement point for a control, mark it UNSUPPORTED/UNKNOWN rather than inventing one.
2. **C1 — inspect configuration and provenance.** Review exact app/runtime/build, privilege model, resource-policy configuration, network policy, secret injection, storage ownership and retention. A vendor statement may guide questions but is not proof of the deployed configuration.
3. **C2 — controlled benign evidence.** Only after a separately approved, disposable test boundary exists, use synthetic inputs and synthetic canary values to verify per-run separation, output caps, owner scoping, report bounds and cleanup. Record raw authoritative observations separately from UI rendering.
4. **C3 — separately authorized enforcement probes.** Deadline/termination, cancellation, egress denial, resource ceilings, path handling and cross-owner denial each need a named test, an explicit expected result and an externally observed enforcement signal. Do not run infinite loops, output floods, traversal payloads, subprocess probes, secret searches or network probes in a third-party mobile interpreter.
5. **C4 — independent review.** Reconcile observed behavior with the actual boundary configuration and documented limitations. A failed or unavailable control blocks the corresponding claim; it must not be averaged away by passing functional cases.

No C2–C4 action is authorized by this document. The existing four-case S/M/P/R matrix remains a finite functional-diagnostics suite and is not a substitute for this security work.

## Claim vocabulary and decision rules

- **VERIFIED:** direct evidence from the enforcement boundary, with exact candidate/build, configuration and observation provenance.
- **OWNER-REPORTED:** owner observed an event; retain the original scope and uncertainty.
- **DOCUMENTED:** a requirement or vendor statement exists; this is not deployed-behavior proof.
- **INFERRED:** reasoned interpretation; never upgrade it to a pass.
- **UNKNOWN:** evidence is absent or the enforcement point is not identified.
- **NOT RUN:** no test was executed.
- **UNSUPPORTED:** the candidate cannot enforce or evidence the required property.

A candidate may be described as suitable only for a narrow trusted-light task if its actual limitations are explicit and that restricted scope is separately accepted. That does **not** satisfy the arbitrary-untrusted-code security gate or authorize a public execution service. If any mandatory security property cannot be externally enforced and observed, do not expose arbitrary user programs through that candidate.

## Relationship to Issue #1 and next step

- The four-case finite suite can establish only basic functional behavior and diagnostics for the exact candidate/build tested.
- LOOP-12 and CASE-04/05/07/08/14/15 remain separate control obligations. The broader SECURITY.md launch gate also includes access control, retention, patching and operational response.
- The actual PocketCode host still needs its own input-to-run-to-authoritative-result-to-report-to-corrected-attempt proof; third-party runtime results do not close that product gate.
- The strongest next desk task is to reconcile a named candidate's actual enforcement boundary and available evidence against this matrix. No candidate/build is currently confirmed as available at $0, and no owner device/proof choices have been supplied. Therefore candidate-specific security scoring remains BLOCKED / UNKNOWN.
- D-004 and D-005 remain unchanged. No stack/provider/runtime selected, no tests executed, no CI claimed, no installation/account/spend/private upload/hosted workload/deployment performed.
