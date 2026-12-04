# NEXT TASK — PocketCode

Updated 2026-12-04. Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`.

## Completed — Issue #1 retention, latency, failure behaviour and provider limits

- Added `AI_COLLAB/ISSUE1_RETENTION_LATENCY_FAILURE_PROVIDER_LIMITS_REVIEW_20261204.md` (source commit `0101266a643c4d90ea611a93da66b1c8218f38dc`) and indexed it (commit `5935fb76045935c9ccd7bbbe5135c643440faf34`).
- Pinned acceptance, browser/PWA storage contracts, execution/recovery contract, provider research, fake coordinator/outbox, dispatch reconciliation, event journal and result receipts.
- Retention: inspected models are in-memory; no durable product store, configured retention/deletion policy or backup is established. Browser storage is best-effort; Home Screen ITP exemption is not permanent-storage protection.
- Latency: model timestamps are caller-supplied deterministic values, not host timings. No target-build duration or latency distribution exists.
- Failure: source models distinguish pre-send lease expiry from post-send ambiguity and require exact-scope authoritative provider reconciliation before retry. They do not prove live enforcement.
- Provider limits: no provider/account/API/build selected; rate, concurrency, execution, output, egress, retention, lookup and billing limits remain UNKNOWN pending exact candidate evidence.
- Issue #1's combined criterion remains NOT SATISFIED. No tests, scripts, workflows or CI run; no live measurement, device action, provider call, installation, account, upload, spend, runtime selection or deployment.

Issue #1 remains OPEN with seven unchecked criteria. C0 remains BLOCKED / INCOMPLETE. Preserve the historical Pyodios artifact and no-rerun rule. D-004 remains active; D-005/D-006 remain $0. Draft PRs #2/#3/#4 remain untouched.

## Next work

- First TODO in `AI_COLLAB/START_HERE_AI.md`: source-only Issue #1 pricing and representative-run cost assumptions review.
- Reconcile dated app/provider pricing and historical free-tier claims with the $0 gate; define a complete cost ledger (account/tier, setup, per-run compute, storage, bandwidth, idle/queue/retention, egress and operational overhead). Mark current price and eligibility UNKNOWN unless exact current evidence is already present in the repository.
- Do not use web/vendor calls, create accounts, start trials, purchase, run workloads, or spend. Do not select a provider or change D-004/D-005/D-006.
- Keep C0 BLOCKED / INCOMPLETE. No live action is authorized: read-only inspection, Pyodios saved-exception probe, S/M/P/R and device/runtime activity require separate exact owner authorization.
- Preserve LOOP-01..14, CASE-01..16 and all D/OD identifiers. Use VERIFIED / OWNER-REPORTED / DOCUMENTED / INFERRED / UNKNOWN / NOT RUN / NOT AUTHORIZED / BLOCKED accurately.
