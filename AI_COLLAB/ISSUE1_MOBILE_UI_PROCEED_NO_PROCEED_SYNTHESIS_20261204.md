# Issue #1 — mobile UI proceed/no-proceed evidence synthesis

**Date:** 2026-12-04  
**Status:** Source-only decision synthesis. No user study, device action, installation, implementation, runtime/provider selection, account, workload, deployment or spend.  
**Decision:** Prioritize interoperability/receipt definition over a new mobile UI prototype. This is not architecture approval or Issue #1 closure.

## Executive decision

**DEFER a broader mobile UI prototype as the next product investment. PROCEED with the provider-neutral interoperability and trustworthy-receipt layer as the next product-definition priority.** A minimal mobile presentation remains a necessary eventual surface, but it is not the differentiator to build out now.

This is a bounded prioritization decision, not a permanent rejection of mobile UI or a validated market pivot. The current mobile runner is an explicitly labeled static simulation. The audited branch has no executable PocketCode browser/PWA host, run API, runtime adapter, real run identity, artifact path or recovery flow. More UI polish would improve presentation of a workflow that cannot yet be demonstrated.

Competitor research also weakens two broad claims: "Python on a phone" and "control coding agents from a phone" are already advertised by existing products. A stronger candidate is the portable bridge between exact source/input, an execution attempt, host-observed evidence, artifacts, recovery and user-approved correction. That advantage remains a hypothesis: reviewed competitor documents do not prove that competitors lack these features.

## 1. Evidence classes

### Directly observed / owner-reported product evidence

- **VERIFIED from repository source:** `prototypes/mobile-runner` is a static interactive simulation. Its fixed examples and copyable sample reports are authored fixtures, not execution results. It has no user-code editor, file import, run dispatch, real stdout/stderr, artifact creation/download, persistence or corrected-attempt lineage.
- **VERIFIED from bounded branch-tree audit:** no executable PocketCode browser/PWA host, server/API, worker launcher, native app project or runtime adapter exists in the audited tree. Model modules and tests do not change that boundary.
- **OWNER-REPORTED, INCONCLUSIVE:** the existing Pyodios project produced an oracle-matching `summary.json`, while its Editor displayed `PythonError`. Preserve the artifact; do not rerun it. This is third-party evidence, not PocketCode acceptance.
- **NOT OBSERVED:** the reviewed project materials contain no target-user interviews, usability sessions, usage/retention data, willingness-to-pay evidence or comparative friction measurements. Target-user and job statements remain hypotheses.

### Vendor claims and desk research

- The iOS baseline records advertised local Python, offline execution, files, consoles, debugging, import/export and stop controls across a-Shell, Carnets, Pyto, Pythonista, Coilbook and a newer Python IDE. These are App Store/developer descriptions, not hands-on verification; prices and availability vary by storefront/build.
- Happy documents phone control, multi-agent support and approvals while agents run on the user's computer. Vibe Kanban documents agent workspaces, worktrees and diff review. CloudCLI describes a PWA/web UI for coding agents. Cline documents phone chat connectors and per-step approvals. Aider documents terminal edit/commit/test loops.
- The competitor roll-up records Anthropic Claude Code cloud sessions and Remote Control through the Claude app. Phone control and "computer can be off" are therefore not safe unique claims.
- These are **documented product/vendor statements**, not independent tests of current behavior and not evidence of PocketCode demand.

### Inference and unknowns

- **INFERRED:** basic mobile Python execution and remote agent control are crowded categories; rebuilding them alone is unlikely to differentiate PocketCode.
- **INFERRED:** a portable receipt and recovery contract could be a more defensible cross-runner value proposition.
- **UNKNOWN:** whether target users have enough pain around provenance, result trust, artifact handoff or correction history to adopt a separate tool; whether competitors already solve these details; whether users accept explicit copy/share; and whether a useful workflow can remain $0.

## 2. Competitive implications

| Category | Existing overlap | PocketCode hypothesis to validate |
|---|---|---|
| Mobile Python | Editors, terminals, notebooks, local execution, files and debugging are advertised | Do not compete on editor/runtime breadth; interoperate with existing runners where evidence can be captured |
| Phone-based agent access | Apps, browser/PWA, chat connectors, remote control and approvals | Vendor-neutral task/result continuity, not phone access by itself |
| Planning and review | Boards, plan/act modes, checkpoints, diffs, Git commits and approvals | Bind an explicit approval to the exact operation and its result |
| Evidence and recovery | Products describe logs, sessions, diffs, task state, resume or rollback | Portable receipt bound to exact inputs, attempt, host-observed lifecycle, output artifacts and uncertainty; recover handoff without rerunning |

Absence of a receipt feature in a README or excerpt is **not proof of absence in the product**. Compare actual workflows hands-on before making public differentiation claims.

## 3. Smallest differentiated workflow worth validating

Limit the hypothesis to one small file-based Python task and one correction cycle. Do not add a general IDE, package manager, notebook, agent marketplace, multi-agent orchestration or direct model integrations.

1. **Explicit task import:** source and named input files, with paths and content digests. No clipboard polling or automatic capture.
2. **Portable identity:** bind exact submitted source/inputs to a new attempt; each correction creates a distinct linked attempt.
3. **Approved execution:** run only through an explicitly selected host; record execution location and actual runtime identity. No host/runtime is selected today.
4. **Truthful receipt:** distinguish request/dispatch from execution; record only host-observed lifecycle facts, exit status when available, stdout/stderr as complete/empty/unavailable/partial/truncated, and measured timing only when measured.
5. **Artifact and publication binding:** inventory output names, sizes and hashes; separate artifact integrity, release authorization, copy/share attempt and recipient acknowledgement. A clipboard-write result does not prove an AI received or read the report.
6. **No-rerun recovery:** if publication/handoff fails after execution, retrieve the same receipt/artifact rather than dispatching code again.
7. **User-approved correction:** preview a proposed patch, require explicit approval, then create a new attempt while preserving prior evidence.

Existing request-manifest, receipt, provenance and report-truthfulness research is relevant design input. It does not prove the current in-memory models are durable, authenticated or host-conformant. Define interoperable fields, transitions and claim boundaries before visual expansion.

## 4. Bounded recommendation

### Proceed now — definition only

- Reconcile task manifest, attempt identity, receipt, artifact and publication states into a concise provider-neutral contract.
- Attribute runner facts to the host that observed them; do not let guest code self-certify termination, isolation or cleanup.
- Define a manual export/copy packet usable with any AI assistant without provider APIs or account connections.
- Prepare falsifiable user questions and a small comparison protocol for existing runners.

### Defer

- Broader mobile UI, visual polish and native-app strategy until a real host/receipt path exists and direct evidence shows target users need it.
- Generic editor, terminal, notebook, chat UI, agent cockpit or duplicate runner features.
- Any UI that depicts simulated states as live execution. The existing simulation may remain a clearly labeled concept/reference.

### Reopen the UI decision when

1. A target segment and recurring task have direct user evidence.
2. A $0 owner-approved host/candidate and exact device/browser context are identified under D-004/D-005/D-006.
3. A real attempt produces a host-attributed receipt and verifiable artifact, with unknowns represented honestly.
4. A small user test shows import → inspect receipt → export to AI → approve correction → new attempt is materially easier or more trustworthy than existing tools.
5. Security, lifecycle, retention, cost and recovery claims are supported independently.

## 5. Issue #1 and governance impact

- Issue #1 remains **OPEN** with all seven criteria unchecked. This review contributes only to the product-decision analysis; it does not satisfy backend comparison, cost, finite/lifecycle, security, retention/latency or real-host criteria.
- The mobile UI criterion remains **NOT SATISFIED**: this is a source-only recommendation, not user validation or a working prototype.
- D-004 remains active; no runtime, framework, provider, database, transport, storage, monetization or native-app strategy is selected.
- D-005/D-006 remain $0. No account, trial, installation, billing, workload, deployment or spend.
- Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13. Do not change PR #2/#3/#4. Preserve Pyodios artifact; no rerun.
- No tests, CI, device actions or implementation were performed.

## 6. Source trail

- `IOS_PYTHON_RUNNER_COMPETITIVE_BASELINE_20261103.md` — iOS runner claims and platform caveats (blob `81d155e4d0ccdacc9122e05e23db01d5dd5c3024`).
- `COMPETITOR_FLOW_HAPPY_20261122.md`, `COMPETITOR_FLOW_VIBE_KANBAN_20261123.md`, `COMPETITOR_FLOW_CLOUDCLI_20261123.md`, `COMPETITOR_FLOW_CLINE_AIDER_20261123.md` — five third-party workflow studies plus Anthropic roll-up (blobs `085d6d70`, `dde27866`, `4877bc8a`, `ab7fadc5`).
- `COMPETITOR_FEATURE_AND_OPEN_SOURCE_REUSE_DEEP_DIVE_20261105.md` — task/evidence/recovery patterns (blob `adddcf35`).
- `PRODUCT_SPEC.md` and `PRODUCT/FIRST_RUN_WORKFLOW.md` — user/job hypothesis and proposed loop (blobs `524479c2`, `213fc452`).
- `ISSUE1_ACCEPTANCE_GAP_AND_EVIDENCE_CROSSWALK_20261204.md`, `ISSUE1_EXECUTABLE_HOST_SOURCE_AUDIT_20261204.md`, `FIRST_RUN_BACKEND_COMPARISON_20261203.md` — host gap and acceptance boundary (blobs `ad96a6b2`, `75b23d57`, `f1bede77`).
- `ISSUE1_PRICING_ASSUMPTIONS_AND_RUN_COST_LEDGER_20261204.md` and `DECISIONS.md` — cost uncertainty and D-004/D-005 constraints (blobs `fb9e79fe`, `e63743a0`).

**Final classification:** DEFER broader mobile UI investment; PROCEED with provider-neutral receipt/interoperability definition; user demand and differentiation remain UNKNOWN pending direct validation.
