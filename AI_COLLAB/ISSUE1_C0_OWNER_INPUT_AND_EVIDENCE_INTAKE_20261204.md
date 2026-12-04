# Issue #1 — C0 owner input and evidence intake record

**Date:** 2026-12-04  
**Status:** Prepared for owner response; no choices or actions authorized.  
**Purpose:** Capture only the facts needed to decide whether a bounded first proof can become eligible. This is not a product questionnaire, architecture recommendation, or blanket permission.

## Current gate result

C0 is **BLOCKED / INCOMPLETE**. The repository has no owner-confirmed target context or exact second candidate/build verified as already available at $0. Candidate-neutral eligibility analysis found zero newly eligible candidates. The audited branch has no executable PocketCode host. Issue #1 remains OPEN.

Do not infer missing answers from prior travel/device context, an app name, a product family, a prior owner-reported observation, or the existence of a static Pages preview.

## Minimum owner inputs

Unknown and not applicable are valid answers. Do not provide passwords, tokens, account identifiers, serial numbers, private source files, or other secrets.

| Input | Minimum useful answer | Why it matters |
|---|---|---|
| Target context | Device class/model if known; OS and version/build; exact browser or app name and version/build; where it will run (browser tab, installed PWA, native app) | Avoid treating different hosts as equivalent |
| Candidate identity | Exact app/product name, version/build and runtime version if visible; whether it is already installed and launches now | Prevent comparing an unverified product family or assuming installation |
| Cost boundary | Confirm that no purchase, trial activation, paid account, credit card, billing activation, usage fee or paid dependency is acceptable | Preserve D-005/D-006 $0 |
| Intended first claim | Choose one: (A) trusted synthetic task compatibility only; (B) arbitrary/untrusted code execution | Determines whether a functional-only probe is even appropriate; option A does not imply security |
| Evidence availability | Which version/about screen, public product documentation, or existing non-sensitive evidence can be inspected | Establish exact build and prerequisites without requesting private uploads |

If more than one candidate is named, record each separately. “Python app”, “free”, “local”, “open source”, or “Pyodide” alone is not an exact candidate identity.

## Action authorization — independent and opt-in

Owner input about a device or candidate is **not** authorization to operate it. Each action below remains NOT AUTHORIZED unless the owner explicitly names it and says yes.

| Action | Current status | Boundary if separately approved |
|---|---|---|
| Read-only inspection of app/about/version information | NOT AUTHORIZED | No settings changes, sign-in, uploads or execution |
| Read-only Pyodios saved-exception observation | NOT AUTHORIZED | Existing session only; no rerun, edits, export, overwrite or artifact-producing action; preserve the existing summary.json and workspace |
| Four-case S/M/P/R finite suite | NOT AUTHORIZED | Exact named candidate/build, fresh disposable workspaces, synthetic inputs only, explicit start/stop and evidence capture; never reuse or overwrite the historical Pyodios workspace |
| Additional action | NOT AUTHORIZED | Must be individually named, bounded and reviewed before action |

This record does not authorize installing/updating apps, enabling trials, creating accounts, signing in, changing device/router settings, private uploads, hosted workloads, billing, spending, runtime/provider/framework selection, deployment, publication, or any security/adversarial probe. No timeout, cancellation, output-flood, infinite-loop, traversal, subprocess, secret or egress test is covered.

## C0 acceptance rule

C0 can be marked **READY FOR A SEPARATE OWNER DECISION** only when all applicable facts are evidenced:

1. Exact target device/OS and execution surface are known.
2. At least one exact candidate/build is confirmed already available, with its runtime and execution locus identified.
3. Authoritative evidence establishes the complete proposed path is $0, including account, billing, network and feature prerequisites; any ambiguity keeps it BLOCKED.
4. The intended proof claim is explicit and does not exceed the candidate's demonstrated boundary.
5. The proposed action has a separate, explicit authorization record naming the candidate/build, action, workspace and exclusions.

C0 readiness is not permission to run. A finite test begins only after the separate action authorization is explicit. A trusted-task result cannot be represented as untrusted-code security proof. Candidate/backend evidence cannot satisfy the separate actual-PocketCode-host gate.

## Evidence intake ledger

Keep one row per candidate and preserve provenance:

| Field | Value |
|---|---|
| Candidate ID | UNKNOWN |
| Exact product/app and build | UNKNOWN |
| Device / OS / execution surface | UNKNOWN |
| Runtime version | UNKNOWN |
| Already installed and currently available | UNKNOWN |
| Execution locus (local / browser-local / remote / hosted) | UNKNOWN |
| Account/network prerequisites | UNKNOWN |
| End-to-end $0 evidence and date | UNKNOWN |
| Inputs / outputs / file-export capability | UNKNOWN / NOT RUN |
| External safety enforcement owner | UNKNOWN / NOT PROVEN |
| Owner-authorized action and exact scope | NONE |
| Gate disposition | BLOCKED / INCOMPLETE |

Evidence labels: VERIFIED, OWNER-REPORTED, DOCUMENTED, INFERRED, UNKNOWN, NOT RUN, NOT AUTHORIZED, BLOCKED. A candidate statement or vendor page is DOCUMENTED, not proof of deployed controls. An owner assertion about installed state remains OWNER-REPORTED until the exact build is observed. No blank cell becomes a pass.

## Resume rule

When the owner supplies any of these facts, update only the corresponding ledger fields, cite the evidence source/date, and re-evaluate C0. Do not repeat the completed source audit, candidate-class comparison, security matrix or host gate map. If the owner supplies no new facts, keep C0 blocked and proceed only with source-only host-contract analysis that can genuinely close an unresolved criterion. Preserve D-004, D-005/D-006, the historical Pyodios artifact, LOOP-01..14, CASE-01..16 and all D/OD identifiers.
