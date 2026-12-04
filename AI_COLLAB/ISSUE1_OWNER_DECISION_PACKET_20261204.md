# Issue #1 — owner decision packet: first proof scope and architecture boundary

**Date:** 2026-12-04  
**Status:** PREPARED for owner review; no decision, authorization, runtime or provider selected.  
**Scope:** Source-pinned decision aid only. No device action, execution, installation, account, spend, deployment or implementation.

## Why a decision is needed now

Issue #1 is open. The repository has a static simulation, not an executable PocketCode host. The frozen four-case suite is ready as a desk protocol, but no second native candidate is confirmed available at $0, and the existing Pyodios result is only artifact-level success with an INCONCLUSIVE full-run outcome. We must not pretend that more paperwork can replace missing device/host evidence.

D-004 prohibits premature runtime/framework/vendor selection. D-005 fixes the budget at $0 unless the owner explicitly changes it. The purpose of this packet is to make the smallest decisions explicit, not to request blanket permission.

## Source-pinned facts

| Source | Blob | Verified fact |
|---|---|---|
| `DECISIONS.md` | `e63743a03a162d1eb350645fc9debb300fd0f163` | D-004: validate before stack/business-model commitment; D-005: $0 default. |
| `ARCHITECTURE.md` | `69d5874f162ecada32edb9c2c02f93a512bcaf9a` | Local/browser and remote execution are candidates; no architecture selected. |
| `PRODUCT/EXECUTION_LOOP_ACCEPTANCE.md` | `c6714c27db52b2962fe8d1c7e6a16829d46a8338` | LOOP-01..14 and CASE-01..16 are proposed; real execution is not implemented/run; CASE-04 expects INCOMPLETE/timed_out on confirmed timeout. |
| `PRODUCT/FIRST_RUN_WORKFLOW.md` | `213fc452c1af824c130c46fc5ef397287eca7253` | Phone-first paste/import → run → inspect → export/report → corrected rerun is the proposed workflow. |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | Public untrusted programs require a disposable external boundary, enforced limits, default-deny egress, secret separation and cleanup. |
| `PRODUCT/ZERO_BUDGET_WORK_PLAN.md` | `248568bed9b6aa0b5810b16d456f09f56d0086dc` | No paid trial/account/billing/workload; if zero-cost conditions are uncertain, continue mock/static/design work. |
| `AI_COLLAB/ISSUE1_OWNER_RUN_COMPARISON_PACKET_20261204.md` | `ececf54b64cdd312eb9d434b3b2cf1745faca4b8` | Existing Pyodios workspace must be preserved; new finite attempts need explicit authorization and fresh workspaces. |
| `AI_COLLAB/ISSUE1_EXECUTABLE_HOST_SOURCE_AUDIT_20261204.md` | `75b23d57142bc9e4dce1211c5a1d441771bb2802` | No executable PocketCode browser/PWA host or runtime adapter exists in the audited tree. |

Live Issue #1 has seven unchecked criteria and no comments granting additional authority. Its requirements include same-suite candidate comparison, pricing, finite and lifecycle behavior, isolation/secrets/egress/cleanup, latency/retention/limits, and an evidence-based mobile-UI decision.

## Candidate classes — what each could and could not prove

| Candidate class | Current evidence | What it can prove next | Hard blockers / non-claims |
|---|---|---|---|
| Existing Pyodios / Pyodide on iPhone | Owner-reported matching `summary.json`; Editor showed PythonError; full run INCONCLUSIVE | A separately authorized read-only saved-exception probe; later finite fixture only in a new workspace if authorized | Third-party app, not PocketCode. Preserve current project/artifact. No timeout, cancellation, isolation or termination claim. |
| Native embedded CPython app | No exact app/build or $0 availability confirmed | Nothing until owner identifies an already-installed, no-cost app/build | Do not install, buy, trial or create account. If absent, BLOCKED / NOT RUN. |
| PocketCode browser/PWA with local WASM | No executable host in audited branch | A future PocketCode-specific local execution and UI-to-run proof after implementation approval | Not available to test now. Browser/WASM alone does not prove hard quotas, hostile-code containment or native process termination. |
| Remote disposable execution | Conceptual architecture and prepared runbook only; Modal is merely named as a candidate there | Could eventually test server-authoritative lifecycle and external limits if a genuinely $0 route is independently verified | No provider selected; account, billing, zero-cost conditions and implementation are unverified. No account/workload without separate explicit approval. |
| Remote user-owned PC | Architecture possibility only; no verified reachable host in this evidence set | Could prove a remote-host workflow if owner identifies an available host and authorizes it | Not a phone-only local path; availability, security and setup unknown. |
| Static Pages prototype | Source audit confirms simulation only | UX and copy/report layout review | Cannot prove execution, backend, lifecycle, artifact bytes, isolation or product acceptance. |

**No winner can be declared.** Candidate availability, current pricing and real-world behavior are not interchangeable with source-level design claims. If a second $0 candidate is unavailable, record the comparison as BLOCKED rather than forcing a two-way score.

## Small owner decisions (separate gates)

1. **First proof target:** identify the exact device + OS/build + browser/app context. Do not infer that Safari, Home Screen PWA, WKWebView, Android WebView and desktop browser are equivalent.
2. **First proof claim:** choose whether the next goal is (a) trusted synthetic-task compatibility only, or (b) execution of arbitrary AI-generated/untrusted code. Option (a) is a narrow functional probe and does not satisfy the security gate; option (b) requires a disposable, externally constrained boundary before execution.
3. **Available candidates:** name only apps/builds already installed and usable at $0. For any hosted path, identify authoritative zero-cost and billing conditions first; otherwise leave it blocked.
4. **Finite actions:** separately authorize any device action. The least-invasive possible first observation is the documented read-only Pyodios saved-exception probe in the existing session. It does not rerun the project or alter `summary.json`, but still requires an explicit yes. The S/M/P/R matrix requires separate explicit authorization and fresh workspaces. No timeout, cancellation, hostile-code or security probes in third-party apps.

## Decision consequences and safe defaults

- If no target/candidate is confirmed, continue static UX, source/contract and threat-model work only; live proof remains NOT RUN.
- If only a trusted synthetic task is approved, report compatibility evidence narrowly and label all containment properties UNKNOWN/NOT PROVEN.
- If arbitrary untrusted code is the intended product claim, do not treat local Pyodios, native interpreter, or browser/WASM as sufficient security evidence without externally enforced limits and a reviewed isolation boundary.
- If no architecture meets $0 with verified controls, stop at the cost boundary; do not activate billing or use promotional credits as proof of zero cost.
- Any future PocketCode host must independently satisfy the technology-neutral C0–C5 map and LOOP/CASE acceptance. Third-party runtime results never close PocketCode product-host criteria.

## Ready-to-reply owner record

The owner can answer in plain text; unknown values may remain UNKNOWN:

- Target device / OS build / exact browser or app build:
- Intended first proof claim: trusted synthetic task only / arbitrary untrusted code:
- Already-installed candidate apps and exact versions:
- Read-only Pyodios saved-exception probe: authorize / do not authorize:
- Four-case S/M/P/R finite suite: authorize / do not authorize:
- Any additional scope: none unless explicitly named:

This record is not a permission slip for installation, spending, accounts, private uploads, hosted workloads, deployment, runtime selection or adversarial testing. Those require separate, explicit approval.
