# Issue #1 — pricing assumptions and representative-run cost ledger

**Date:** 2026-12-04  
**Status:** SOURCE-ONLY REVIEW; no current price reverified, no cost measured, no candidate eligible or selected.  
**Scope:** Reconcile existing repository pricing evidence with D-005/D-006 and define a reproducible all-in cost calculation for the frozen representative task. No web/vendor calls, accounts, trials, workloads, installs, payment methods, billing changes or spend.

## Executive result

**No defensible numeric cost-per-run estimate can be made from the repository evidence.** Historical documents contain dated app-store prices, free-tier claims, provider pricing-page descriptions and cache multipliers, but do not contain a complete current rate card for an exact candidate/build/account/region or measured usage for the fixed task. The right result is **UNKNOWN / NOT RUN**, not $0 and not a guessed estimate.

The frozen task is the unchanged 1,939-byte Python source plus a small synthetic CSV, decimal-safe aggregation and one `summary.json`; it requires only the Python standard library and expects no network side effect. This is a useful *functional* representative workload, but its actual CPU, memory, wall time, bytes transferred, storage duration and provider billable units have never been measured. A tiny task can still incur minimum billing quanta, startup/idle time, control-plane requests or fixed plan costs.

D-005/D-006 remain a hard $0 ceiling. “No new provider charge observed” is not equivalent to verified $0 all-in cost. No account/provider/runtime/host choice is made here.

## Source-pinned evidence and freshness

| Repository source (blob SHA) | What it actually supports | Pricing status for this decision |
|---|---|---|
| `PRODUCT/ZERO_BUDGET_WORK_PLAN.md` `248568bed9b6aa0b5810b16d456f09f56d0086dc` | No paid account/trial/payment/workload; free tiers/open source do not prove $0 | Active policy, not rates |
| `DECISIONS.md` `e63743a03a162d1eb350645fc9debb300fd0f163` | D-004 validation gate; D-005 $0; credits are not $0 proof | Binding decision |
| `AI_COLLAB/CHATGPT_INITIAL_PROVIDER_REVIEW.md` `00536f27ef17f0a63cfabb4db7025a4dd040f7a0` | 2026-10-20: Modal CPU/memory; Daytona vCPU/memory/storage; Cloudflare Containers/Workers/DO/logs; E2B Hobby credit and Pro base+usage | Historical; current rates/terms/eligibility UNKNOWN |
| `AI_COLLAB/IOS_PYTHON_RUNNER_COMPETITIVE_BASELINE_20261103.md` `81d155e4d0ccdacc9122e05e23db01d5dd5c3024` | 2026-11-03 US/AU snapshot: a-Shell/Carnets Free; Pyto free + IAP (US $7.99/$14.99); Pythonista US $9.99; Coilbook claims free runs; another IDE free + IAP | Historical storefront evidence, not current local price/feature entitlement |
| `AI_COLLAB/ZERO_BUDGET_ORIGIN_OPTIONS_20261112.md` `e6e05d79d002979e170f658cf53e302b91f81d63` | 2026-11-12: Cloudflare Pages limits; Netlify 300-credit hard pause; Vercel Hobby caveats | Historical hosting claims; no current account/usage/deploy verified |
| `AI_COLLAB/CLAUDE_PROVIDER_AND_LANES_INDEPENDENT_AUDIT_20261111.md` `a269625af7cbe7c0542f20af845a393ecdbbc67c` | 2026-11-11 model-specific cache multipliers/TTLs; extra architect/editor calls add cost | Dated; not complete token rates or approved API path |
| `AI_COLLAB/FIRST_RUN_BACKEND_COMPARISON_20261203.md` `f1bede7708511d759f6f3bd419425ed46c3b7f7a` | Local Pyodide/CPython may avoid hosted fees; app access, availability and host costs unverified | Potentially low spend, not proven $0 |
| `AI_COLLAB/ISSUE1_OWNER_RUN_COMPARISON_PACKET_20261204.md` `ececf54b64cdd312eb9d434b3b2cf1745faca4b8` | Requires exact app/build, already-installed status, payment/account and cost evidence | Prepared only; NOT RUN |
| `AI_COLLAB/ISSUE1_CANDIDATE_NEUTRAL_ZERO_BUDGET_ELIGIBILITY_GATE_20261204.md` `cebcaf8c047b3cf2e1585ae23b8393bb9f48a797` | Unknown cost/account/build blocks eligibility; credits do not prove $0 | No candidate newly eligible |
| `AI_COLLAB/PRODUCT_FIXED_TASK_COMPARISON_WORKSHEET_20261028.md` `c883ccd45e78758997642861623351957c1d31a1` | Frozen task/source parity and cost-evidence protocol; historical app-size/store notes | Workload only; no resource measurements |

## Reconciliation: what “free” means—and does not mean

1. **Local interpreter:** an already-available app on an owned device may avoid hosted compute charges, but IAP/subscription/feature gates, storefront, data, storage, battery and maintenance remain. Old listings do not prove today's required-feature price.
2. **Browser-local Pyodide/WASM:** local compute may avoid a remote meter, but PocketCode has no executable host. Hosting/builds, bandwidth, storage, compatibility and support remain; static Pages simulation is not execution.
3. **Static hosting:** historical Cloudflare/Netlify free tiers do not guarantee current eligibility or unlimited operation. Count credits, pauses, builds, requests, bandwidth, logs and related services. GitHub Pages remains non-sensitive static UX only.
4. **Remote execution:** Modal, Daytona and Cloudflare have layered resource meters; E2B's dated Hobby credit is finite. Each needs current rate cards, billing units and exact isolation mode. A credit/free plan is not recurring $0 or proof no payment method is needed.
5. **AI provider APIs:** manual copy/paste avoids a PocketCode API call, not the user's separate AI-service cost/quota. Direct calls add input/output/cache/tool/retry costs. Historical cache multipliers are incomplete; exact model/API/rates are required. Multi-agent patterns add requests.
6. **Open source / app size:** permissive licensing does not remove integration/maintenance/hosting costs. The worksheet's 1.5 GB Carnets size is a dated footprint, not a run price or free-space proof.

## Representative-run cost ledger (required fields)

For one unchanged fixed-task attempt, capture the exact candidate/account/region/plan/API/SDK/build and effective rate-card version/date. Keep **one-time setup**, **monthly fixed**, **marginal per-run**, and **user-side opportunity costs** in separate columns. Do not hide fixed costs by dividing them away.

| Cost component | Minimum measurement / pricing basis | Current PocketCode evidence |
|---|---|---|
| App/runtime access | Storefront, purchase/IAP/subscription, paid feature gate, required account | UNKNOWN; old store snapshots only |
| Compute | Actual billable vCPU/GPU seconds, memory GB-seconds, startup/teardown, minimum quantum and rounding | NOT RUN; no host |
| Idle/queue | Provisioning, warm pool, waiting, keep-alive and post-run idle billed time | UNKNOWN |
| Storage | Temporary disk/volume/snapshot GB-time, artifact bytes, retention/deletion interval | UNKNOWN; no durable product store |
| Network | Ingress/egress bytes, request counts, NAT/public IP, data-transfer tiers; include zero-network assertion only if enforced | NOT RUN; fixed task expects no network |
| Control plane | Worker/HTTP/queue/DB/Durable Object invocations, orchestration and retries | UNKNOWN; no remote architecture |
| Logs/observability | Ingested bytes, retained GB-time, traces/metrics and export | UNKNOWN |
| AI API (optional) | Input/output tokens, cache writes/reads and TTL, tool calls, retries, model/API rate version | NOT APPLICABLE to manual handoff; no API selected |
| Build/deploy | Build minutes, artifact storage, deployment credits and preview traffic | Existing static preview only; current quotas UNKNOWN |
| Recovery/retry | Duplicate or failed attempts that still bill, idempotency and reconciliation costs | NOT RUN |
| Operations | Monitoring, abuse handling, support, backups, security controls and minimum plan fees | UNKNOWN; no service selected |
| User-side costs | Data plan, battery/electricity, local storage, app purchase and time/friction | Not measured; report separately from provider invoice |

### Calculation contract

For a hosted path, calculate each billable component from raw usage and the matching effective rate card, including provider minimums/rounding:

`C_run = C_compute + C_idle + C_storage + C_network + C_control + C_logs + C_AI + C_retry + C_other_marginal`

Report separately:

- `C_setup`: one-time setup/integration/account/domain costs.
- `C_fixed_month`: required monthly plan, minimum spend, reserved capacity or subscription.
- `C_run`: marginal cost for this exact run, including failed/retried work.
- `C_month(N) = C_fixed_month + N × C_run` only when usage is linear; otherwise use the actual tier/credit/volume schedule and show each component.
- `C_user`: app purchase, device/data/battery/storage and user time, not silently mixed into provider invoice.

For an on-device path, record provider compute as NOT APPLICABLE only after confirming execution is local; report app access and user-side costs independently. Do not report `$0/run` when any required field is UNKNOWN, a paid feature gate is unresolved, a free credit is consumed, or fixed fees are required. If all direct incremental provider charges are demonstrably absent, the narrow label is **$0 incremental provider charge for this measured run**, not “free to operate”.

## Required measurement sheet for the fixed task

Before an authorized run, freeze candidate/build, region/tier, fixture hashes, fresh workspace, timings, resource/usage payload, artifact retention, traffic/requests, logs, retries and effective rate card. Reconcile settled usage/invoice; retain failed attempts and minimum charges. Missing billable metrics stay UNKNOWN.

For local apps, record the exact target-storefront listing and feature gate, installed-before-session status, offline/network behavior, file import/export availability, storage footprint, and any purchase/subscription requirement. The owner-run packet's no-install/no-trial/no-payment gate remains in force.

## Disposition and next gate

- **Numeric representative-run estimate:** UNKNOWN / NOT RUN.
- **Current $0 eligibility:** no candidate newly eligible; all provider/hosted routes remain BLOCKED pending exact current terms and owner authorization. Local paths remain candidates only when exact already-available app/build and free feature access are confirmed.
- **Architecture/provider:** NOT SELECTED. D-004 unchanged.
- **Budget:** D-005/D-006 remain $0. No billing, credits, trials, accounts or workload may be activated to improve this estimate.
- **Issue #1:** pricing criterion NOT SATISFIED; overall Issue #1 remains OPEN with seven unchecked criteria. This review does not close the cost criterion.

Next useful proof, if later separately authorized: one exact, already-available local candidate's no-payment feature access and the unchanged finite fixture, while recording actual user/device costs separately. If no candidate is available, continue static UX and contract work; do not force a hosted alternative.

## Explicit non-actions

No current vendor page was fetched; no rate was refreshed. No accounts, credentials, billing, credits, trials, installations, app purchases, deployments, provider calls, fixed-task runs, CI or measurements occurred. No provider/runtime/host was selected. This document is source reconciliation and a measurement contract, not a cost quote or permission to spend.
