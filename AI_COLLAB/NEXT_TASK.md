# NEXT TASK — PocketCode

Updated 2026-12-04. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`.

## Completed this unit — Issue #1 security evidence and claim boundaries

- Added and indexed `AI_COLLAB/ISSUE1_SECURITY_EVIDENCE_AND_CLAIM_BOUNDARY_20261204.md`.
- Re-read live Issue #1 (still OPEN; seven criteria unchecked; no comments), D-004/D-005, SECURITY, ARCHITECTURE, LOOP/CASE acceptance, EXECUTION_CONTRACT, PRODUCT_SPEC and FIRST_RUN_WORKFLOW.
- Converted each security control into its actual enforcement owner and minimum acceptable evidence: isolation, unprivileged identity, quotas, output/file bounds, egress, secret separation, authorization, input safety, artifact release, cleanup/retention, report/log privacy, runtime provenance and operational response.
- Added explicit insufficient-evidence examples to prevent false positives: UI timeout is not termination; WASM is not by itself proof of isolation; regex redaction does not prove secret separation; file-list visibility does not prove artifact bytes/release; vendor claims are not deployed configuration.
- Defined C0–C4 evidence sequencing and claim vocabulary. No security probes are authorized by the document.
- Reaffirmed that S/M/P/R proves only finite functional behavior; it cannot satisfy LOOP-12 or the separate CASE-04/05/07/08/14/15 and launch-control obligations.
- No candidate currently has security proof. Candidate-specific scoring remains BLOCKED / UNKNOWN until exact candidate/build and enforcement boundary are identified.
- No code/tests/workflows/PRs changed; no tests/device actions/fixtures executed; no runtime/provider selection, account, spend, hosted workload, private upload or deployment. No CI result claimed.

## Completed this unit — candidate-neutral $0 eligibility and proof-readiness gate

- Added and indexed `AI_COLLAB/ISSUE1_CANDIDATE_NEUTRAL_ZERO_BUDGET_ELIGIBILITY_GATE_20261204.md`.
- Source-pinned the owner decision packet, backend desk comparison, owner-run packet, host-neutral gate map, security evidence matrix, D-004 and D-005.
- Defined a conjunctive eligibility gate: exact identity/build, already-available status, verified end-to-end $0 prerequisites, account/network requirements, execution locus, real input/output capability and claim suitability. Unknown cost is not zero; free download/free tier/open source/local labels are insufficient.
- Reconciled six candidate classes. No candidate is newly eligible: Pyodios retains limited owner-reported historical evidence and an INCONCLUSIVE full run; native CPython identity/price/availability are unknown; PocketCode executable host is absent; remote options remain unverified; static Pages is UX-only.
- Defined the evidence bundle and explicit gate transitions. Eligibility permits proposing a separately authorized finite test, not running it. Functional comparison cannot prove security or actual PocketCode-host acceptance.
- No web pricing, device action, test, installation, account, spend, hosted workload, private upload, runtime selection, deployment, code/test/workflow or PR change. Existing Pyodios artifact remains protected. Issue #1 remains OPEN; D-004 active and D-005 $0.

## Next work

- Continue Issue #1 with a precise owner-input and evidence-intake record that captures only missing facts needed to unlock C0: exact target device/OS/browser or app build, already-installed $0 candidate identities, intended first proof claim, and separately named finite actions. Make unknowns explicit; do not turn the record into blanket authorization.
- If no new owner facts are available, continue architecture-neutral review of the existing host contract and identify any unresolved acceptance criteria that can be closed by source evidence alone without re-auditing completed documents.
- Keep candidate comparison BLOCKED if a second exact $0 candidate is not verified. Do not use web pricing claims, install/trial, create accounts, or substitute a hosted service.
- Preserve the Pyodios artifact; saved-exception probe and four-case S/M/P/R remain NOT AUTHORIZED / NOT RUN. No adversarial testing in third-party mobile interpreters.
- Actual PocketCode host remains absent from audited branch. No stack/provider/runtime selected; D-004 active; D-005 remains $0. Do not modify draft PRs #2/#3/#4.
- Preserve LOOP-01..14, CASE-01..16 and all D/OD identifiers. Use VERIFIED / OWNER-REPORTED / DOCUMENTED / INFERRED / UNKNOWN / NOT RUN / UNSUPPORTED accurately.
