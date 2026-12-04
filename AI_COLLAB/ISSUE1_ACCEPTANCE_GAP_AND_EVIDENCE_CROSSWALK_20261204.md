# Issue #1 — acceptance gap and evidence crosswalk

**Updated:** 2026-12-04  
**Status:** Desk reconciliation only. No device action, installation, script execution, account, spend, runtime selection or implementation authorization.  
**Purpose:** Reconcile Issue #1 acceptance with the fixture, workflow, desk comparison and prior Pyodios evidence.

## Executive finding

Issue #1 is **OPEN**. The packet prepares a Pyodide/WASM vs native-CPython comparison, but does not yet prove the actual PocketCode browser/PWA host, report handoff or correction/recovery workflow.

Keep three layers separate: (1) runtime-substrate feasibility (Pyodide/WASM vs native CPython); (2) existing-tool competition (e.g. a-Shell and one native IDE, neither currently confirmed available/priced); and (3) actual PocketCode product acceptance (browser host, run identity, truthful evidence, report handoff, recovery and corrected rerun). A pass at 1 or 2 does not prove 3. Pyodios is a third-party app, not PocketCode; the Pages simulation is not an executable runner.

## Evidence reconciliation and correction

### Pyodios — existing partial evidence must be preserved

The Pyodios device baseline records owner-reported app 1.1.0 Build 7, Pyodide 314.0.5 and Python 3.14.2. It also records that the owner inspected an existing summary.json and confirmed the exact success oracle. The visible Editor result was [Bridge/executePython] PythonError; the Error Log contained only Editor: PythonError, without a traceback.

Correct classification:

- **DIRECTLY OBSERVED (owner-reported):** success artifact exists and its parsed values match the frozen oracle.
- **DIRECTLY OBSERVED (owner-reported):** editor bridge displayed PythonError; Error Log had no useful traceback.
- **INCONCLUSIVE:** complete run outcome, because the bridge error is unresolved despite the correct artifact.
- **NOT RUN / UNKNOWN:** malformed-input fixture in a fresh project; trustworthy process exit status; export/read-back byte equality; normal-relaunch persistence; saved-exception probe; timeout/cancellation acceptance and security properties.

Do not describe Pyodios as wholly untested, but do not upgrade artifact-level success into a full run PASS. **Preserve the existing success project and artifact; do not rerun or overwrite it.** The older device protocol's next diagnostic is a read-only saved-exception Console probe in the existing session. That is a possible owner-authorized next observation, not something ChatGPT can execute or infer.

This corrects the broad "both candidates NOT RUN" wording in the newer packet: the new packet's comparison session has not been run; Pyodios has prior partial owner-reported artifact evidence. Native CPython remains without a named, verified, already-available app candidate.

### Candidate identity and comparison scope

| Candidate / layer | What it can establish | Current status | What it cannot establish |
|---|---|---|---|
| Pyodios / Pyodide on owner's iPhone | Third-party local Pyodide fixture behavior and its file workflow | Prior artifact-level success; full run INCONCLUSIVE; malformed case NOT RUN | PocketCode browser host, app integration, hostile-code isolation or product acceptance |
| Native embedded CPython app | Local native-interpreter control if an exact app/build is already available | No exact app/build confirmed in current evidence; NOT RUN | PocketCode product workflow or hostile-code isolation |
| PocketCode browser/PWA build | Actual product host, UI-to-run binding, host evidence, report and recovery | No real executable runner build established; static Pages preview is simulation only | Cannot be inferred from Pyodios or isolated harness results |
| Existing local app baseline (e.g. a-Shell plus one native IDE) | Competitive friction and workflow evidence | Desk research only; current availability/pricing not verified | Does not by itself validate PocketCode's run receipt or recovery model |

Do not force a false "strongest two" selection. For substrate feasibility, use Pyodios and only a native app the owner confirms is already available at $0. Product differentiation additionally requires a real PocketCode build and an existing-tool control. If a second candidate is unavailable, mark BLOCKED / NOT RUN; do not install or pay.

## Issue #1 acceptance crosswalk

| Issue #1 acceptance criterion | Current evidence | Gap / next proof |
|---|---|---|
| Compare strongest two backend candidates using same suite | Fixture is frozen and locally sanity-checked. Pyodios has prior artifact-level success but bridge-level INCONCLUSIVE result. No native app/build confirmed. | Confirm exact candidates and device availability; run only owner-authorized finite fixture cases. Separately test an actual PocketCode host when one exists. |
| Current pricing assumptions and estimated cost per representative run | $0 project constraint is clear. Existing desk research contains storefront snapshots/vendor claims, not current Brazil storefront verification. | Record app price/tier/account gates and network requirements from the owner's current storefront without purchase. Local marginal execution cost may be near-zero but is not proof of total cost or PocketCode hosting cost. |
| Success, syntax error, runtime error, timeout, cancellation, output limits and file output | Frozen success/malformed-header fixture is defined. Pyodios success artifact was owner-inspected; Editor bridge error remains unresolved. | Add distinct finite syntax-error and runtime-exception fixtures; do not conflate malformed CSV with syntax/runtime errors. Test timeout/cancel/output limits only in a separately authorized, externally constrained boundary. Verify actual file export/read-back. |
| Per-job isolation, secret separation, restricted networking and cleanup | Design/research warnings exist; no suitable live containment test is established. | Keep UNKNOWN / NOT RUN. Require a separately designed, disposable, externally constrained environment and independent evidence; never probe secrets or network from third-party mobile apps. |
| Latency, failure behavior, retention and provider limits | No current target-build timing or retention measurements. Pyodios docs describe session/timeout/file-size behavior; documentation is not measured enforcement. | Capture setup/run time and interruption states on exact builds; record documented limits separately from observed limits and verify retention terms before relying on them. |
| No secrets/private files/paid commitment/public endpoint without approval | Preserved as project constraints; synthetic-only plan. | Continue enforcing $0, synthetic-only, no public execution endpoint and no private uploads. This is a governance constraint, not a tested security PASS. |
| Decide whether to proceed to mobile UI prototype | Competitive research says generic phone Python execution is not differentiated; evidence/recovery/AI-correction layer is the hypothesis. | No-go on broad execution-backend/UI commitment until a real host and evidence lifecycle are demonstrated. A clearly labelled static concept is not acceptance evidence. |

## Corrected phased proof sequence

### Phase 0 — owner/device availability gate

Before any live action, owner identifies the target device/OS, exact apps already installed, their versions, and which finite actions are authorized. No installs, trials, payment, accounts, uploads, hosted services, deployment or runtime selection. If a required comparator is absent or paid, record BLOCKED / NOT RUN.

### Phase 1 — preserve and resolve existing Pyodios evidence

- Preserve the prior success workspace; do not rerun or overwrite it.
- If authorized, perform the documented read-only saved-exception probe; retain exact output.
- Only if separately authorized, run the malformed-header fixture once in a fresh project and record error/artifact status. Exit status is UNAVAILABLE unless genuinely exposed.
- Export/read back the existing artifact only if non-destructive. This remains third-party runtime evidence.

### Phase 2 — native local control

Proceed only if the owner confirms an exact native CPython app is already available at $0. Use the same frozen source/fixtures, separate fresh workspaces, no packages and no adaptations. If it requires installation, payment, account or trial, stop that candidate and record BLOCKED / NOT RUN. Do not substitute a different task.

### Phase 3 — actual PocketCode host

Do not claim this phase can be performed against the static Pages simulation. It requires a real, owner-accessible PocketCode browser/PWA build with an actual execution path. Then verify source/input binding, run identity, host-observed status, bounded stdout/stderr, artifact bytes/hash/export, report provenance, and no-rerun recovery. Simulated states must remain labelled SIMULATED.

### Phase 4 — lifecycle and containment gates

Finite syntax/runtime fixtures may be tested after authorization. Timeout, cancellation, limits, isolation, secret separation, egress and cleanup need separately designed external enforcement. Never run infinite loops, resource exhaustion, secret/network probes, traversal or subprocess tests in third-party apps. A timeout banner or Stop press is not termination proof.

### Phase 5 — cost and product decision

Record current storefront price/account gates and observed friction. Separate app price, subscription, hosting/bandwidth, provider usage and device costs. A paid-tier dependency fails the $0 gate. Do not select a runtime or commit to a broad UI before product-layer proof.

## Evidence vocabulary and resume state

Retain owner-reported provenance. Use VERIFIED, INFERRED, UNKNOWN and NOT RUN precisely; keep script result, host status, artifact, publication and cleanup states separate.

**Current decision:** Issue #1 remains OPEN. No runtime is selected. Pyodios prior artifact evidence is partial and inconclusive at the editor/run boundary; native comparator and actual PocketCode host are not established. No new device test or script execution was performed in this reconciliation.

**Next action:** wait for the owner's explicit device/app/scope choice for any live session. Until then, use this crosswalk for bounded desk analysis only.
