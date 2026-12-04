# NEXT TASK — PocketCode

Updated 2026-12-04. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`.

## Completed — Issue #1 pricing assumptions and representative-run cost ledger

- Added `AI_COLLAB/ISSUE1_PRICING_ASSUMPTIONS_AND_RUN_COST_LEDGER_20261204.md` (final source commit `7bee698a0f188e4f1a9a70f8bcc72beafd62ebfe`; 1,427 words) and indexed it (commit `7c399ff2cd913378fa675ea36373ca3d23628f7a`).
- Reconciled the $0 policy and D-004/D-005/D-006 against historical provider, app-store, static-host and model-cache pricing evidence.
- Classified old prices/free-tier statements as dated, region/model-specific snapshots—not current entitlement or zero-cost proof. Local execution may avoid hosted metering but does not erase app purchase/IAP, device/data/storage/battery or maintenance costs. Manual AI copy/paste avoids PocketCode API calls but not the user's separate AI-service costs.
- Defined a complete ledger for app access, compute, idle/queue, storage, network, control plane, logs, optional AI API, build/deploy, retries, operations and user-side costs; added per-run/monthly formulas and a future evidence capture/reconciliation sheet.
- Numeric representative-run cost remains UNKNOWN / NOT RUN: no exact eligible candidate/account/region/rate card or measured resource usage exists. Pricing criterion NOT SATISFIED. No current rates refreshed, no web/vendor call, account, trial, workload, install, billing or spend.

Issue #1 remains OPEN with seven unchecked criteria. No candidate newly eligible or selected. C0 remains BLOCKED / INCOMPLETE. D-004 unchanged; D-005/D-006 remain $0. Preserve Pyodios artifact/no-rerun; draft PRs #2/#3/#4 untouched.

## Next unit

Source-only synthesis of whether evidence supports proceeding to a narrow mobile UI prototype or pivoting toward an interoperability/receipt layer:
- Reconcile the existing iOS runner competitive baseline, competitor workflow studies, product hypothesis and Issue #1 acceptance.
- Separate directly observed user demand from vendor claims, desk research and hypotheses. Identify the smallest differentiated workflow and what remains unvalidated.
- Make a bounded proceed / defer / pivot recommendation without selecting a runtime/provider, implementing UI, changing D-004/D-005/D-006 or claiming user validation.
- Keep Issue #1 open; no device action, account, workload, deployment or spend. Preserve LOOP-01..14, CASE-01..16 and all D/OD identifiers.
