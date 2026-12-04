DONE: Completed the Issue #1 retention, latency, failure-behaviour and provider-limits source review.

Created `AI_COLLAB/ISSUE1_RETENTION_LATENCY_FAILURE_PROVIDER_LIMITS_REVIEW_20261204.md` (source commit `0101266a643c4d90ea611a93da66b1c8218f38dc`) and indexed it (commit `5935fb76045935c9ccd7bbbe5135c643440faf34`).

Source-pinned conclusions:
- `FakeOutboxStore`, `EventJournal` and `ResultReceiptStore` are in-memory conformance models, not durable storage. No production retention/deletion policy, durable store or backup is established.
- Browser storage contracts distinguish write, read-back verification, manifest commit, export and client acknowledgement. Best-effort quota/eviction remains; WebKit's first-party Home Screen web-app exemption from the seven-day ITP cap is not permanent retention or backup.
- Model timestamps are caller-supplied deterministic inputs. No target-build timing, end-to-end duration or p50/p95/p99 measurement exists. Strict IndexedDB durability may add latency/battery use, but that is a documented trade-off, not a PocketCode benchmark.
- Failure models distinguish pre-dispatch lease expiry (reclaimable) from post-dispatch intent (reconcile first). Ambiguous dispatch requires exact identity/request/provider/API/endpoint/account/region/idempotency match, active documented retention and authoritative lookup; otherwise hold UNKNOWN. Timeout/lost connection is not worker termination proof.
- Provider research is historical desk research. No exact provider/account/API/build is selected or verified; current rate/concurrency, wall-time, resource/output, egress, lookup/idempotency retention, regional and billing limits remain UNKNOWN.

This is source/design evidence only. Issue #1 remains OPEN with seven unchecked criteria; the combined retention/latency/failure/provider-limit criterion is NOT SATISFIED. C0 remains BLOCKED / INCOMPLETE. D-004 active; D-005/D-006 remain $0. Preserve Pyodios artifact/no-rerun. Draft PRs #2/#3/#4 untouched.

No tests, scripts, workflows, CI, live measurements, device actions, provider calls, installations, accounts, uploads, hosted workloads, spend, runtime/provider/host/storage selection or deployment. No acceptance PASS claimed.

Continuity:
- `AI_COLLAB/INDEX.md` — index commit `5935fb76045935c9ccd7bbbe5135c643440faf34`.
- `AI_COLLAB/START_HERE_AI.md` — item 13 DONE; item 14 is next TODO.
- `AI_COLLAB/NEXT_TASK.md` — next unit is source-only pricing and representative-run cost assumptions review.

Next: perform that bounded cost-ledger review using only repository evidence; no web/vendor calls or spend. Unknown current prices remain UNKNOWN.

Evidence: VERIFIED / DOCUMENTED / INFERRED / UNKNOWN / NOT RUN / NOT AUTHORIZED / BLOCKED.