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

## Next work

- Continue Issue #1 with a source-pinned, candidate-neutral reconciliation of what a genuine $0 candidate would need to disclose/prove at each enforcement boundary. Do not invent candidate availability, cost or capability.
- If no exact candidate/build is confirmed as already available at $0, retain BLOCKED / UNKNOWN and improve the architecture-neutral owner decision/evidence plan; do not install, trial, subscribe, create accounts or substitute a hosted service.
- If owner supplies target and candidate details, verify exact build, execution location, permissions, resource controls, network/secret boundaries and cost/account prerequisites before proposing any test.
- Any live security probe requires a separately approved disposable boundary and explicit named scope. Never test infinite loops, output floods, traversal, subprocess, secrets or egress in third-party mobile interpreters.
- Preserve the existing Pyodios success artifact; never rerun or overwrite it. Read-only saved-exception probe remains NOT AUTHORIZED until explicit owner approval. Four-case S/M/P/R remains NOT RUN and separately gated.
- Actual PocketCode host remains absent from audited branch. No stack/provider/runtime selected; D-004 active; D-005 remains $0. Do not modify draft PRs #2/#3/#4.
- Preserve LOOP-01..14, CASE-01..16 and all D/OD identifiers. Use VERIFIED / OWNER-REPORTED / DOCUMENTED / INFERRED / UNKNOWN / NOT RUN / UNSUPPORTED accurately.
