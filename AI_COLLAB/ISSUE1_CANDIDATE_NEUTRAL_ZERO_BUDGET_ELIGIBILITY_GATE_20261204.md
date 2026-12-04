# Issue #1 — candidate-neutral $0 eligibility and proof-readiness gate

**Date:** 2026-12-04  
**Status:** Desk-only decision aid; no candidate newly verified, selected, or tested.  
**Scope:** Convert the existing candidate comparison, owner decision packet, security matrix and host gate map into a repeatable eligibility test. No web pricing claims, installs, accounts, device actions, execution, hosted workload, spend or deployment.

## Executive result

**Current result: no eligible candidate is established.** This is not a finding that no free candidate exists; it means the repository evidence does not identify an exact, already-available candidate/build and prove its zero-cost prerequisites. The correct status is **BLOCKED / UNKNOWN / NOT RUN**, not a guessed winner or a forced comparison.

A candidate can enter a finite functional comparison only after its identity, availability, execution location and cost boundary are established. It can enter a security comparison only after the actual enforcement boundary and its evidence are known. Neither gate alone proves the PocketCode product host.

## Source-pinned basis

| Source | Blob SHA | Use in this gate |
|---|---|---|
| `AI_COLLAB/ISSUE1_OWNER_DECISION_PACKET_20261204.md` | `6df30c912581283e7542ff73f9036cb4d1dfa97f` | Six candidate classes; owner choices; no winner or authorization |
| `AI_COLLAB/FIRST_RUN_BACKEND_COMPARISON_20261203.md` | `f1bede7708511d759f6f3bd419425ed46c3b7f7a` | Pyodide/WASM vs native CPython desk comparison only |
| `AI_COLLAB/ISSUE1_OWNER_RUN_COMPARISON_PACKET_20261204.md` | `ececf54b64cdd312eb9d434b3b2cf1745faca4b8` | Frozen finite suite, evidence capture and no-spend constraints |
| `AI_COLLAB/ISSUE1_HOST_NEUTRAL_VERTICAL_SLICE_GATE_MAP_20261204.md` | `508bd555f969b70c003541e8c684e534f146828f` | Separate candidate proof and actual PocketCode host proof |
| `AI_COLLAB/ISSUE1_SECURITY_EVIDENCE_AND_CLAIM_BOUNDARY_20261204.md` | `01a386df9f734933b60912ff6b3bb781faa57339` | Enforcement-owner evidence; security claims and false positives |
| `DECISIONS.md` (source SHA recorded in owner packet) | `e63743a03a162d1eb350645fc9debb300fd0f163` | D-004 validate before selection; D-005 $0 default |
| `SECURITY.md` (source SHA recorded in gate map) | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | Disposable boundary, external limits, default-deny egress, secret separation and cleanup |

## Eligibility gate: all conditions are conjunctive

A candidate is **ELIGIBLE FOR FINITE FUNCTIONAL COMPARISON** only when all rows below have affirmative, attributable evidence. One UNKNOWN is enough to keep it BLOCKED.

| Gate | Required evidence | If absent |
|---|---|---|
| Identity | Exact product/app, version/build, runtime version and platform | UNKNOWN; do not compare by product family/name |
| Availability | Owner confirms it is already installed or otherwise already usable without a new install/commitment | BLOCKED; no installation or trial |
| Cost | Current authoritative price and feature gates; no billing activation, paid account, required credit card, usage charge or paid dependency | BLOCKED if uncertain; promotional credits do not establish $0 |
| Account/network | Whether login, remote service, network access or provider account is required; exact data path | UNKNOWN; no account creation or upload |
| Execution locus | On-device, browser-local/WASM, remote user-owned host, or hosted provider; identify which component executes code | UNKNOWN; do not infer local execution from UI labels |
| Input/output capability | Evidence that the exact build can accept the frozen source/fixtures and expose real output files and export/read-back | NOT RUN until observed under authorization |
| Scope suitability | Trusted synthetic-only versus arbitrary untrusted code; candidate's stated and evidenced boundary | Restrict claim or BLOCKED; do not overclaim security |

The $0 test is a hard ceiling, not a ranking preference. “Free download”, “free tier”, “open source”, “local”, “no server fee” and “free trial” are not equivalent to a verified zero-cost end-to-end run. Record recurring/usage costs, prerequisites and paid feature gates separately. Unknown cost is not zero.

## Candidate-class disposition on current repository evidence

| Candidate class | Current status | What is missing before eligibility |
|---|---|---|
| Existing Pyodios / Pyodide on iPhone | **PARTIAL HISTORICAL EVIDENCE; NOT ELIGIBLE FOR A NEW RUN YET** | Exact current installed build/platform confirmation for this session and explicit owner authorization. Preserve the prior oracle-matching artifact; the Editor showed PythonError and full run is INCONCLUSIVE. |
| Native embedded CPython app | **BLOCKED / UNKNOWN** | Exact already-installed app/build, current $0 availability, account/feature gates, and actual file workflow. Product-family examples are not candidate identities. |
| Future PocketCode browser/PWA + local WASM | **NOT AVAILABLE IN AUDITED TREE** | Executable PocketCode host and runtime adapter do not exist in audited branch. A future implementation would require D-004 owner approval and separate host acceptance. |
| Remote disposable execution | **BLOCKED / UNKNOWN** | Exact provider and deployed boundary, authoritative zero-cost terms, account/billing prerequisites, external enforcement and explicit approval. A name in a runbook is not availability or selection. |
| Remote user-owned PC | **BLOCKED / UNKNOWN** | Owner-identified reachable host, exact execution service/build, no-cost access, network/data path and security boundary. |
| Static Pages simulation | **INELIGIBLE FOR EXECUTION COMPARISON** | It is a UI simulation; it cannot execute the frozen task or prove backend, lifecycle, artifacts or containment. It remains useful for UX review only. |

No candidate should receive an overall score while identity, cost, functional correctness or a critical evidence dimension is UNKNOWN. A third-party runtime can at most establish candidate/backend evidence; it cannot satisfy the separate PocketCode host proof.

## Evidence bundle required to unlock a candidate

For each candidate, assemble one small, source-linked record containing:

1. **Identity snapshot:** device/OS, app/browser exact version/build, runtime version, install/availability state and date observed.
2. **Zero-cost proof:** authoritative current price/feature-gate evidence; account, billing, credit-card and usage prerequisites; explicit STOP if any condition is uncertain or potentially billable.
3. **Execution map:** where code runs; what receives source/files; whether code or artifacts leave the device; network requirements; service/provider dependencies.
4. **Authority map:** who enforces CPU/time/memory/process/disk/output/concurrency limits, egress denial, secret separation, artifact release and cleanup. Name the actual enforcement component, not merely the UI/runtime.
5. **Capability map:** import/paste, exact input preservation, stdout/stderr/status/exit visibility, real file creation, export/read-back and report provenance.
6. **Authorization record:** exact finite actions and exclusions approved by the owner. Preparation documents are not permission.

Evidence labels: **VERIFIED** (direct source or observation, with exact identity/date), **OWNER-REPORTED**, **DOCUMENTED** (candidate/vendor documentation, not deployment proof), **INFERRED**, **UNKNOWN**, **NOT RUN**, **BLOCKED**. Never upgrade DOCUMENTED or OWNER-REPORTED to VERIFIED without the required evidence.

## What each gate permits—and does not

- **Eligibility complete:** permits proposing the separately authorized harmless finite comparison. It does not authorize a run.
- **Finite suite authorized and completed:** may establish task compatibility, malformed-input behavior, artifact handling and friction for those exact builds. It does not establish timeout/cancel, hostile-code containment or production security.
- **Security boundary evidenced:** may support only the specific controls directly proved at the named enforcement points. A WASM label, timeout banner, UI disappearance, regex redaction, file list or vendor statement is insufficient by itself.
- **Actual PocketCode host implemented and accepted:** only then can the product-specific input → execution → authoritative result → artifact/report → corrected distinct attempt be evaluated. Candidate results cannot substitute for it.

The existing Pyodios artifact remains protected. Do not rerun or overwrite it. The saved-exception probe remains unauthorized; the four-case S/M/P/R suite remains NOT RUN and separately gated. Do not run adversarial payloads in third-party mobile interpreters.

## Next decision rule

1. If the owner identifies an exact already-available $0 candidate, verify the eligibility bundle before proposing a finite run.
2. If no such candidate is identified, keep all relevant rows BLOCKED / UNKNOWN and continue architecture-neutral source/contract work. Do not search for a replacement by installing, trialing, creating accounts or invoking hosted services.
3. If the only eligible candidate is Pyodios, do not fabricate a two-candidate comparison; record the comparison as **BLOCKED: second candidate unavailable/unverified** and preserve the limited historical evidence.
4. Keep D-004 active and D-005 at $0. Issue #1 remains OPEN until the required candidate and separate PocketCode-host proof layers are actually satisfied.

**Current disposition:** candidate-neutral gate complete; zero candidates newly eligible; no runtime/provider/architecture selected; no live action authorized or performed.
