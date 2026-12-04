# Issue #1 — host-neutral vertical-slice readiness and gate map

**Date:** 2026-12-04  
**Scope:** Desk-only synthesis of the live Issue #1, D-004/D-005, security baseline, LOOP/CASE acceptance, first-run spec and source audit. No implementation, runtime/provider selection, execution, device action, account, spend or deployment.

## Executive decision

**Do not start a runner implementation or call Issue #1 proven yet.** The audited branch has a static simulation, not an executable host. The repository's architecture and runtime remain deliberately undecided under D-004, while D-005 keeps the budget at $0. The correct next activity is to prepare a bounded, owner-reviewable architecture decision and host conformance contract—not silently choose a PWA framework, local Pyodide, remote sandbox, native app or vendor.

Issue #1 has two distinct proofs that must not be conflated:

1. **Candidate/backend proof:** compare the strongest two genuinely available $0 candidates against the same frozen suite, with honest evidence for correctness, limits, security, latency and cost.
2. **PocketCode product proof:** demonstrate that an actual PocketCode host performs the phone workflow, binds the user's inputs to a real run, captures authoritative evidence, produces a truthful report, preserves prior attempts and supports correction/recovery.

A third-party interpreter can inform (1), but cannot pass (2). A static Pages simulation passes neither execution proof.

## Source-pinned basis

| Source | Exact blob | Decision-relevant fact |
|---|---|---|
| `DECISIONS.md` | `e63743a03a162d1eb350645fc9debb300fd0f163` | D-004 prohibits premature stack/vendor/framework selection; D-005 is $0. |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | Public user programs require disposable, separately constrained execution, external quotas, default-deny egress, secret separation, access control, cleanup and review before launch. |
| `PRODUCT_SPEC.md` | `524479c2b64e47d892de64ace617c84f9e452c59` | Product loop is paste/import → run → inspect → report → corrected rerun; execution location and framework are open; no broad IDE required. |
| `PRODUCT/EXECUTION_LOOP_ACCEPTANCE.md` | `c6714c27db52b2962fe8d1c7e6a16829d46a8338` | LOOP-01..14 and CASE-01..16 define the acceptance surface; LOOP-12 and the real execution criteria are not proven. |
| `PRODUCT/CONTROLLED_PYTHON_PROOF_RUNBOOK.md` | `68e7615d0ae36f1d3adce4feb0c3ba302e126a2f` | A controlled-run plan exists, but is prepared/not executed and requires owner/provider/billing/safety approval. Its Modal reference is a candidate in a runbook, not an approved selection. |
| `AI_COLLAB/ISSUE1_ACCEPTANCE_GAP_AND_EVIDENCE_CROSSWALK_20261204.md` | `ad96a6b2d7f0ccbb3a9afb6e735059f2aca51188` | Pyodios has prior artifact-level success but the full run is INCONCLUSIVE; native candidate and actual PocketCode host are unestablished. |
| `AI_COLLAB/ISSUE1_INTEGRATED_FINITE_SUITE_MATRIX_20261204.md` | `59215ebda51a15abb954b6df348cb76ea962be65` | Four finite cases are defined, but not run; timeout/cancel/security tests are separate gates. |
| `AI_COLLAB/ISSUE1_EXECUTABLE_HOST_SOURCE_AUDIT_20261204.md` | `75b23d57142bc9e4dce1211c5a1d441771bb2802` | Audited branch contains static simulation, no executable PocketCode host/API/worker/runtime adapter. |

Live Issue #1 is still open and has seven unchecked acceptance criteria. Its current body asks for candidate comparison, current cost, success and failure behavior, timeout/cancellation/output/file proof, isolation/secrets/egress/cleanup, latency/retention/limits, and an evidence-based mobile-UI decision. There are no issue comments adding owner authorization or narrowing those criteria.

## Required proof layers

### Layer A — owner-approved architecture boundary

Before source implementation, the owner must approve a decision packet that answers only the choices needed to start a bounded vertical slice:

- Intended first proof surface: target device/OS and exact browser/app already available.
- Whether the first proof is a trusted-local experiment, a separate constrained execution service, or another explicitly described boundary. This is a decision question, not a recommendation.
- Exact already-available $0 candidate(s), including app/build/version and any account/network requirements. Missing or paid candidates are BLOCKED, not replaced by installing or subscribing.
- Which finite synthetic actions are authorized and which are explicitly excluded.
- Whether the chosen proof can meet the security posture required for its intended users. A trusted-light local interpreter must not be presented as safe for arbitrary untrusted code.

This approval does not authorize billing, installation, account creation, private uploads, public endpoints, deployment or hostile-code tests unless each is expressly included. D-004 and D-005 remain active.

### Layer B — minimum host contract (technology-neutral)

Whatever architecture is later approved, the actual PocketCode host must demonstrate all of the following before it is called a working vertical slice:

1. **Input provenance:** user-initiated paste/import only; exact source and selected input files are bound to one immutable attempt. Validate names, sizes and file count before use.
2. **Attempt identity:** create a unique ExecutionId before dispatch; retries after ambiguous transport outcomes must not silently create duplicate runs. Keep CommandId, EffectId, DispatchAttemptId, ExecutionId and PublicationAttemptId distinct.
3. **Authoritative lifecycle:** host/coordinator—not script output or a browser timer—records accepted/running/terminal state. PASS requires confirmed completion and exit 0; FAIL requires confirmed program failure; uncertain, cancelled, timed-out or infrastructure states remain INCOMPLETE unless the relevant terminal proof exists.
4. **Bounded observations:** stdout/stderr, checks, duration, output count and report size are bounded. Every unavailable or truncated field is explicit. Script-written “PASS” text is untrusted program output.
5. **Artifact provenance:** output files are enumerated, path/size/count checked, tied to the exact attempt and integrity-checked before user-initiated release. A UI file list is not proof of downloadable bytes.
6. **Report/handoff:** one user-initiated copy action produces a bounded plain-text report with source/runtime metadata, exact run identity, actual lifecycle and exit evidence, output/truncation status, and unknowns. Clipboard failure leaves selectable text.
7. **Correction/recovery:** previous attempts remain immutable; edited code creates a distinct attempt. After reload/disconnect, recover authoritative state or say it is unknown—never infer success from stale UI.
8. **Safety boundary:** the execution environment is separate/disposable and externally constrained for untrusted programs. Enforce CPU/time/memory/process/disk/output/concurrency limits and default-deny egress outside submitted code; keep credentials out; prove teardown/cleanup. If a candidate cannot demonstrate these, restrict its claim to an explicitly trusted-light task and do not expose arbitrary user code.

This contract is a checklist for evaluating future options. It does not specify a protocol, database, storage engine, runtime, framework or provider.

### Layer C — staged acceptance, no skipped gates

| Stage | Proof required | What it does not prove |
|---|---|---|
| C0: availability/authorization | Owner identifies exact existing device/build/candidates and finite authorized actions | No execution result |
| C1: candidate finite suite | Four-case S/M/P/R matrix on fresh workspaces; preserve old Pyodios artifact | No isolation, timeout, cancellation or PocketCode host acceptance |
| C2: host happy/failure path | Real PocketCode input → actual run → authoritative result → artifact/report → corrected distinct attempt | No adversarial containment proof |
| C3: lifecycle/robustness | Bounded output, interruption/reconnect, idempotency, export/read-back, cleanup and retention | No untested egress/secret/isolation claims |
| C4: security boundary | Independently evidenced isolation, secret separation, egress policy, resource limits and actual termination | No production launch by itself |
| C5: product decision | Evidence-backed decision to continue, narrow, or stop mobile UI investment | No permission to spend or launch publicly |

Do not run infinite loops, output floods, path traversal, subprocess, secret or network probes in a third-party mobile interpreter. These require a separately approved and externally constrained boundary. The current four-case matrix intentionally excludes them.

## Current evidence ledger

- **VERIFIED:** source audit found no executable PocketCode host in the audited branch tree.
- **VERIFIED:** Issue #1 acceptance plan is still proposed/not implemented or run.
- **OWNER-REPORTED:** existing Pyodios success artifact matched the oracle; Editor bridge showed PythonError. Full run remains **INCONCLUSIVE**. Preserve the project/artifact; do not rerun or overwrite it.
- **NOT RUN:** new four-case comparison; native CPython comparison; actual PocketCode host flow; timeout/cancellation; output caps; file export/read-back; retention; cleanup; isolation; secret separation; egress.
- **UNKNOWN:** exact available native app/build, candidate current pricing, actual PocketCode host architecture and all unmeasured device/runtime behavior.
- **BLOCKED by current governance:** implementation stack choice before D-004 evidence/owner approval; any non-$0 or potentially billable action without explicit approval.

## Resume instruction

Next continuation should not repeat the source audit or invent a stack. Continue with a source-pinned decision packet that narrows the exact owner choices and compares only options already supported by verified $0 availability evidence. If that evidence is absent, record the candidate as UNKNOWN/BLOCKED and continue architecture-neutral contract work. Do not edit product source, workflows, draft PRs #2–#4, runtime settings or deployment. Issue #1 stays OPEN until the required proof layers have real evidence.
