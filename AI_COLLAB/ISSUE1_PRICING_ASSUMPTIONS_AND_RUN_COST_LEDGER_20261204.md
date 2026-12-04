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
| `PRODUCT/ZERO_BUDGET_WORK_PLAN.md` `248568bed9b6aa0b5810b16d456f09f56d0086dc` | No paid account/trial/payment/billing/workload; free tiers and open source do not prove zero cost; stop if billing terms uncertain | Active policy, not a price list |
| `DECISIONS.md` `e63743a03a162d1eb350645fc9debb300fd0f163` | D-004 validates before stack/business model; D-005 $0 default; promotional credits are not $0 proof | Binding decision |
| `AI_COLLAB/CHATGPT_INITIAL_PROVIDER_REVIEW.md` `00536f27ef17f0a63cfabb4db7025a4dd040f7a0` | 2026-10-20 snapshot: Modal CPU/memory rates; Daytona vCPU/memory/storage rates; Cloudflare Containers plus Workers/DO/logs; E2B Hobby one-time credit and Pro base+usage | Historical vendor-page descriptions; exact rates, billing units, current terms and account eligibility UNKNOWN |
| `AI_COLLAB/IOS_PYTHON_RUNNER_COMPETITIVE_BASELINE_20261103.md` `81d155e4d0ccdacc9122e05e23db01d5dd5c3024` | 2026-11-03 US/AU storefront snapshots: a-Shell and Carnets listed Free; Pyto free download with IAP (US Lite $7.99 / Full $14.99); Pythonista 3 US $9.99; Coilbook first-party free-run claim; another IDE free download with IAP | Historical, region-specific listing evidence, not today's target-storefront price or exact feature entitlement |
| `AI_COLLAB/ZERO_BUDGET_ORIGIN_OPTIONS_20261112.md` `e6e05d79d002979e170f658cf53e302b91f81d63` | 2026-11-12 snapshot: Cloudflare Pages Free limits (500 builds/month, one concurrent build, 20,000 files, 25 MiB/asset; static asset requests described free/unlimited); Netlify Free 300 monthly credits with hard pause and deploy/bandwidth/request consumption; Vercel Hobby caveats | Historical static-host claims; no current entitlement, usage or deployment verified |
| `AI_COLLAB/CLAUDE_PROVIDER_AND_LANES_INDEPENDENT_AUDIT_20261111.md` `a269625af7cbe7c0542f20af845a393ecdbbc67c` | 2026-11-11 cache write/read multipliers and TTL/model/API caveats for Anthropic, OpenAI and Gemini; an extra architect/editor model call can increase cost | Dated model-specific cache research; not complete current token rates or an approved API path |
| `AI_COLLAB/FIRST_RUN_BACKEND_COMPARISON_20261203.md` `f1bede7708511d759f6f3bd419425ed46c3b7f7a` | Local Pyodide/WASM and native CPython may avoid hosted per-run fees, but app price, availability, host/bandwidth/device constraints are unverified | Potentially low incremental vendor spend, not proven $0 candidate |
| `AI_COLLAB/ISSUE1_OWNER_RUN_COMPARISON_PACKET_20261204.md` `ececf54b64cdd312eb9d434b3b2cf1745faca4b8` | Current run packet requires exact app/build, app already installed, payment/account prerequisites and cost evidence; no trial/payment | Prepared protocol only; NOT RUN |
| `AI_COLLAB/ISSUE1_CANDIDATE_NEUTRAL_ZERO_BUDGET_ELIGIBILITY_GATE_20261204.md` `cebcaf8c047b3cf2e1585ae23b8393bb9f48a797` | Candidate eligibility is conjunctive; unknown cost/account/build blocks comparison; promotional credits do not establish $0 | No candidate newly eligible |
| `AI_COLLAB/PRODUCT_FIXED_TASK_COMPARISON_WORKSHEET_20261028.md` `c883ccd45e78758997642861623351957c1d31a1` | Frozen task, source/input parity, fresh workspace and cost-evidence requirements; app-size and app-store notes are historical | Workload definition only; no measured resource consumption |

## Reconciliation: what “free” means—and does not mean

1. **Local interpreter:** execution may add no hosted compute charge when it runs on an already-owned device in an already-available app. This is only a possible zero-*incremental vendor bill* path. A one-time app purchase/IAP, required paid feature, subscription, app-store region, network/data use, storage pressure, battery/electricity and maintenance still matter. Existing app-store snapshots do not prove today's price or whether the required import/export feature is free.
2. **Browser-local Pyodide/WASM:** no remote execution meter is implied by local computation, but PocketCode has no executable host in the audited tree. Static hosting/builds, bandwidth, storage, browser/device compatibility, data transfer and support remain separate. A static Pages simulation is not an execution candidate.
3. **Static hosting:** historical Cloudflare Pages and Netlify free-tier descriptions are not guarantees of today's eligibility or unlimited all-in operation. Credit caps, paused deployments, build limits, requests, bandwidth, logs and related services must be included. Existing GitHub Pages preview is owner-approved for non-sensitive static UX only; no deployment or new account is authorized.
4. **Remote execution:** Modal's CPU/memory metering, Daytona's vCPU/memory/storage, Cloudflare's layered Containers/Workers/Durable Objects/logging and E2B's dated one-time Hobby credit/paid Pro structure all require current exact rate cards and the exact isolation mode. A credit is finite subsidy, not recurring $0. “Free plan” does not establish that the full workflow fits within it or avoids a payment method.
5. **AI provider APIs:** copy/paste handoff avoids a PocketCode-initiated API call. It does not make the user's separate AI service free or guarantee its quota. Direct model calls add input, output, cache-write/read, tool, retry and possibly fixed-plan costs. Historical cache multipliers are not a complete cost estimate; model, API surface, token counters, TTL and effective rate must match. Architect/editor or multi-agent patterns add requests and can raise cost.
6. **Open source / app size:** a permissive licence can avoid licence fees but does not prove zero integration, maintenance, hosting or user-device cost. The worksheet's 1.5 GB Carnets size is a dated storage-footprint observation, not a monetary run cost or evidence of free disk space.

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

Before a future authorized run, freeze: candidate identity/version; region/account/tier; exact source/input hashes; fresh workspace; start/finish timestamps; CPU/memory/disk and exact provider usage payload; startup/queue/run/teardown durations; artifact size and retention; ingress/egress and request counters; logs; retry count; effective rate card; invoice/usage-page reconciliation after billing settles. Capture setup separately. Preserve unsuccessful attempts and minimum charges. If a provider cannot expose a billable metric, mark it UNKNOWN and do not estimate it as zero.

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
