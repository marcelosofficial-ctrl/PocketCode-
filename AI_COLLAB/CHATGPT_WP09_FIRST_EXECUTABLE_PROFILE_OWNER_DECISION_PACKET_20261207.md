# PocketCode — first executable profile owner decision packet

**Date:** 2026-12-07  
**Unit:** 133  
**Status:** DECISION PREPARATION ONLY — no profile selected, no execution authorized.

## Decision requested

Before any executable runner implementation or security promise, choose the first product scope:

- **A — Fixed/allowlisted task proof:** one narrowly defined synthetic task and deliberate failure case; no arbitrary user-selected program or package installation.
- **B — User-submitted Python convenience:** the user supplies and explicitly starts a script in a documented local/browser convenience environment; no claim that malicious code is safely contained.
- **D — Defer execution:** keep Slice 1 static and Run unavailable until a suitable, demonstrable execution boundary is available.

**C — Arbitrary untrusted-code execution** is a separate future capability, not a synonym for B and not a low-cost variation of A. It requires a separately approved, externally constrained OS/VM boundary and evidence for egress, resource enforcement, trusted termination, cleanup and durable lifecycle reporting. It is not being offered as a currently eligible first-proof option.

No option is selected by this packet. A recommendation is not an owner decision.

## Why this decision is necessary

The product specification requires a task-appropriate execution boundary and explicitly excludes unrestricted arbitrary-code execution from the MVP. It also says user code is untrusted and that isolation/resource claims must match demonstrated controls. The proposed execution contract is not an implemented or approved API; it expects bounded input, authenticated ownership, truthful terminal evidence, default-deny egress, and separately authorized artifact release.

The current branch is a static task-intake preview. There is no executable PocketCode host/runtime adapter, browser runner, worker, runtime loader, execution API or persistence implementation. WP-08 provider resource containment and WP-09 browser-local boundary work remain design/source research, not host/provider proof. Stock Pyodide/WASM, a browser Worker, iframe origin separation, MessagePort and worker termination do not independently establish hostile-code isolation, hard CPU/memory/disk limits, trusted deadlines or process-tree cleanup.

This is therefore a product-scope decision first. It must not be silently converted into a runtime, origin, host, framework, storage, transport or provider decision.

## Profile comparison

| Profile | First proof may establish | It must not claim |
|---|---|---|
| **A — fixed/allowlisted task** | Whether one frozen, synthetic Python task can complete the mobile run/inspect/report loop; expected output and one deliberate failure can be compared against known fixtures | General-purpose Python, arbitrary user code, package installation, adversarial-code containment, hard resource quotas or production readiness |
| **B — user-submitted convenience** | Whether users value submitting their own scripts in a clearly disclosed local/browser environment; actual supported subset and observed behavior can be documented | That malicious scripts cannot access data available to that environment; hard CPU/memory/disk limits; reliable termination/cleanup unless independently evidenced; safe multi-tenant execution |
| **D — defer** | Static intake/report/continuity work can continue without implying execution capability; boundary and cost evidence can mature first | Any current executable PocketCode workflow or positive run acceptance |
| **C — future hostile-code capability** | Only after an approved external OS/VM boundary is selected and its enforcement is independently demonstrated | That a browser sandbox, WASM runtime, UI timer, worker termination call or protocol token alone is sufficient |

### Recommendation (not a decision)

Prefer **A** as the smallest first product-loop proof if the owner wants execution research to proceed. It limits the initial task surface and can falsify the workflow hypothesis without implying a general Python runner. Keep B as a distinct later convenience hypothesis. Choose D if even a narrow proof cannot be supported without crossing the current cost, trust or device constraints. Do not advance C without a separately approved boundary and evidence plan.

## Minimum invariants for any eventual execution profile

1. Treat submitted source, filenames, files, stdout/stderr, diagnostics, generated artifacts and AI-produced code as untrusted at every parse, render, storage and reporting boundary.
2. Never expose PocketCode, AI-provider, Git, user or host credentials/private APIs to guest code.
3. Default-deny network access. CORS, a local origin, an iframe, WASM or a Worker is not by itself an egress control.
4. Do not claim hard CPU, memory, disk, wall-clock, process-tree or cleanup guarantees without enforcement and observations from a trusted boundary.
5. Preserve missing or ambiguous evidence as UNKNOWN/INCOMPLETE. Guest output, printed success, UI animation, HTTP acceptance and a client-side timeout are not authoritative terminal evidence.
6. Keep execution outcome separate from job disposition and artifact release. A successful run does not itself authorize artifact download/publication.
7. Disclose supported language/runtime version, package subset, file behavior, network, persistence, data exposure, interruption behavior and known limits before a user starts execution.
8. Keep source review, model/fake tests, desktop browser, iOS Safari tab, installed PWA, WKWebView, Android, native and provider evidence lanes separate.

## Required evidence and gates

**For A:** freeze the exact task/script, synthetic input bytes, expected output bytes, deliberate failure, runtime/version and evidence fields before any authorized run. A pass can establish only that this fixed loop worked under the tested conditions. It does not validate arbitrary user programs or containment.

**For B:** before any run, document the trust/permission model, data reachable to the script, supported Python/package surface, file import/export behavior, network policy, resource limits (including those not enforced), interruption behavior, residual state and user disclosure. If malicious-code isolation is required, B is the wrong profile.

**For C:** first identify a $0-eligible external OS/VM candidate; prove host/guest separation, egress enforcement, CPU/memory/disk quotas, trusted deadlines, process-tree termination, host log/output bounds, restart/reconciliation, cleanup and abuse controls. WP-08 remains a prerequisite. A provider marketing page or fake adapter is not evidence.

**For every profile:** preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13 exactly. Keep Issue #1 OPEN until its own seven acceptance criteria have evidence. Do not rerun the preserved Pyodios artifact or infer native comparator/actual-host acceptance.

## Cost, authority and present state

- Budget remains **$0**. No paid account, trial, billing enablement, provider workload, public execution endpoint, host operation or spend is authorized.
- Slice 1 approval covers only the bounded static intake preview and associated source/test changes. It does not authorize this runner or any profile.
- Run remains disabled. Static preview and source assertions are not execution, browser, device, accessibility or security proof.
- No runtime, origin, host, framework, storage, transport or provider has been selected.
- WP-08 and WP-09 remain BLOCKED / NOT IMPLEMENTED / NOT RUN. Issue #1 remains OPEN; all seven acceptance criteria are unchecked.

## Owner response

Please select **A**, **B**, or **D** for the first executable product scope, or explicitly request a separate future evaluation of **C**. The choice authorizes only the next scoped planning step; it does not by itself authorize provider spend, external execution, deployment, public exposure, a security claim or a change to canonical acceptance. Any additional authority must be recorded separately.

## Source pins

- PRODUCT_SPEC.md — 524479c2b64e47d892de64ace617c84f9e452c59
- PRODUCT/EXECUTION_CONTRACT.md — 128a00a9b2a335514814cab76fb5781fe8f9f858
- AI_COLLAB/PRODUCT_HYPOTHESIS_CARD_20261028.md — b98bfbc152323eba655aa4840a5a2f8f72cb8d3b
- AI_COLLAB/EXECUTION_PATH_DECISION_MATRIX_20261029.md — 0cba74e0e3b24c9157ed91b83443151567efd146
- AI_COLLAB/CHATGPT_WP08_RESOURCE_CONTAINMENT_TEARDOWN_AUDIT_20261207.md
- AI_COLLAB/CHATGPT_WP09_BROWSER_EXECUTION_BOUNDARY_READINESS_AUDIT_20261207.md
- AI_COLLAB/CHATGPT_WP09_PRIVATE_MESSAGEPORT_PROTOCOL_CONSISTENCY_AUDIT_20261207.md
- AI_COLLAB/CHATGPT_WP09_EXECUTION_TRUST_MODEL_SCOPE_AUDIT_20261207.md

**Work performed:** source/decision synthesis only. No code or tests edited/run; no browser/device/provider/host action; no build, deployment, account or spend.
