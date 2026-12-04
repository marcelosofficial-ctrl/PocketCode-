# NEXT TASK — PocketCode

Updated 2026-12-04. Active branch: pocketcode-ai-workflow-director-research-2026-10-28.

## Completed this unit — Issue #1 semantic request / attempt provenance trace

- Added `AI_COLLAB/ISSUE1_SEMANTIC_REQUEST_ATTEMPT_PROVENANCE_TRACE_20261204.md` (source commit `f29ad7ac8db8e618b3fe4ac88b01a175da9ed313`) and indexed it.
- Pinned the current acceptance, execution/recovery, lifecycle/receipt, projection, receipt-model and report source blobs by exact SHA.
- Identified a bounded design-to-model traceability gap: current observations/receipts correlate to an attempt, but the typed projection and receipt shape do not expose a first-class canonical source/input request-manifest digest through correction and report handoff.
- Specified neutral minimum request-manifest fields and retry/correction/out-of-order rules, mapped to LOOP-01/07/09 and CASE-13/16. This is a proposal, not implementation or acceptance evidence.
- No source, tests, workflows, canonical acceptance files or draft PRs changed. No code or fixture executed; no device action, install, account, spend, private upload, hosted workload, runtime/provider selection or deployment. No CI result claimed.
- Issue #1 remains OPEN with seven unchecked criteria; C0 remains BLOCKED / INCOMPLETE. Preserve the existing Pyodios artifact and no-rerun rule. D-004 remains active; D-005/D-006 remain $0.

## Next work

- Continue source-only review of a remaining Issue #1 criterion not already covered by the source audit, host gate map, security matrix, candidate/$0 analysis, lifecycle contract or semantic-request trace.
- Prefer a bounded, source-pinned gap in artifact provenance/release, report-copy truthfulness, or retention/latency/provider-limit evidence. Do not repeat completed analysis or claim a design note satisfies live acceptance.
- Keep C0 BLOCKED / INCOMPLETE. No live action is authorized: read-only inspection, Pyodios saved-exception probe, S/M/P/R, and any other device/runtime activity require separate exact owner authorization.
- Do not modify draft PRs #2/#3/#4, choose a runtime/provider/host, or relax D-004/D-005/D-006. Preserve LOOP-01..14, CASE-01..16 and all D/OD identifiers. Use VERIFIED / OWNER-REPORTED / DOCUMENTED / INFERRED / UNKNOWN / NOT RUN / NOT AUTHORIZED / BLOCKED accurately.
