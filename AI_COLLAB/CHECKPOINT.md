DONE: Completed the Issue #1 security evidence and claim-boundary matrix. Added `AI_COLLAB/ISSUE1_SECURITY_EVIDENCE_AND_CLAIM_BOUNDARY_20261204.md`, indexed it, and updated NEXT_TASK.
Re-read the live Issue #1 (still OPEN, seven unchecked criteria, no comments), D-004/D-005, SECURITY, ARCHITECTURE, LOOP/CASE acceptance, EXECUTION_CONTRACT, PRODUCT_SPEC and FIRST_RUN_WORKFLOW.
The matrix maps each security control to its enforcement owner and minimum evidence: disposable isolation, unprivileged identity, resource/output/file quotas, egress, secret separation, authorization, input/archive safety, artifact ownership/release, cleanup/retention, report/log privacy, runtime provenance and operational response. It records common false positives, a C0–C4 safe proof sequence, and claim vocabulary.
Key finding: none of the candidates currently has security proof. The four-case S/M/P/R suite establishes only finite functional behavior; it does not satisfy LOOP-12 or separate timeout/cancellation/output/path/egress/secret/isolation/cleanup obligations. UI timeouts, WASM labels, regex redaction, file lists and vendor statements are not enforcement evidence. Candidate-specific scoring remains BLOCKED / UNKNOWN until exact candidate/build and boundary are known.
Issue #1 remains OPEN. No owner device/proof choices have been supplied. No security probes are authorized by this document. D-004 remains active; D-005 remains $0. Existing Pyodios artifact stays protected.
No code, tests, workflows or PRs changed; no fixtures/device tests executed; no runtime/provider selected, account, spend, hosted workload, private upload or deployment. No CI result claimed.
Commits:
- `01a386df9f734933b60912ff6b3bb781faa57339` — security evidence matrix
- `0b7506665b8bc289e3a144195fe5b5420458385c` — INDEX
- `e48db9732933359f11773f08f91c2279f5e5d88c` — NEXT_TASK
- final commit updates START_HERE, STATE and CHECKPOINT together
Next: continue candidate-neutral $0 evidence analysis. Do not invent availability or capability. If no exact candidate/build is confirmed already installed and free, keep it BLOCKED / UNKNOWN and improve architecture-neutral decision preparation. Any live security probe requires an exact disposable boundary and separate explicit authorization. Preserve the existing Pyodios artifact; its read-only probe and S/M/P/R suite remain NOT AUTHORIZED / NOT RUN.
