# NEXT TASK — PocketCode

Updated 2026-12-04. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`.

## Completed — Unit 25: D-INT-04 publication/receipt source audit

At pinned HEAD `6c1d49c11774563027a02b057f06c75ec624e9fd`, inspected `scripts/result_receipts.py`, its focused tests, `report_contract.py` and report tests. Added `AI_COLLAB/ISSUE1_DINT04_PUBLICATION_RECEIPT_SOURCE_AUDIT_20261204.md` (1,145 words), source commit `e306c0f8de774de987277a5f5d4ce5cb83609c2f`.

Findings: publication references an immutable receipt by receipt ID (which identifies one receipt revision in this store); optional idempotency key scope is (receipt ID, destination, key); its fingerprint binds caller-supplied boolean outcome and observation time, not report bytes. Tests already cover same-key replay, changed outcome/time conflict, new-key retry, destination scope and basic validation. The format-1 renderer consumes arbitrary caller mappings and is not joined to a receipt-derived report snapshot. No report format, byte length/digest, host copy evidence or recipient acknowledgement is bound in PublicationAttempt. The audit names only those non-duplicative gaps and future test dimensions gated by D-INT-04.

D-INT-04 remains OPEN. T7 remains BLOCKED pending receipt projection, exact serialization/UTF-8/newline rules, bounds, digest/length coverage, key scope and outcome vocabulary. T8 normative assertions remain BLOCKED. No code/tests/workflows/format/key scope changed; no tests/CI/device execution.

## Next unit — Unit 26

Perform a source-only D-INT-05 artifact provenance and release-evidence audit at a freshly pinned HEAD. Trace the existing artifact bytes, digest/length, object version, receipt membership, attempt association, quarantine, release authorization snapshot and transfer grant through implementation and focused tests. Distinguish model integrity/authorization behavior from trusted producer provenance, durable storage and real host enforcement. Identify only concrete gaps not already covered by existing tests or prior audits. Do not change D-INT-05, OD-01..13, code, tests, release semantics or canonical IDs. Keep provenance-specific T9 and adapter/host acceptance BLOCKED; no test execution or live proof.
