# Unit 150 — release-transfer cancellation reason guard audit

Date: 2026-12-07
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`
Base HEAD: `dff8173eb7771821608de9c8fc2a1ab6beed0c88`

## Scope and exact source pins

This is a source/test coverage audit only. No production or test files are changed.

- `scripts/result_receipts.py`: `fb35c47e5b423f2b56b6631095b24a595b0a8a18`
- `scripts/test_result_receipts.py`: `5ddf77b52c3e8419c13e99210a327e0a87d3405e`

Public entry point: `ResultReceiptStore.cancel_release_transfer(grant_id, *, reason, now_ms)`.

## Current behavior

The helper validates `reason` first. A value that is not a string, or a string whose trimmed value is empty, raises:

```text
ReceiptConflict("release cancellation requires a reason")
```

This happens before timestamp validation, grant lookup, aggregate replacement, or event append. A valid reason then proceeds through time, grant-state, and lifecycle checks. A repeated cancellation with the same reason returns the existing grant; a different reason conflicts. Completed grants cannot be retroactively cancelled.

Focused tests cover a successful cancellation, same-reason replay, rejection of cancellation after completion, and a stale event-time rejection. They do not directly exercise the initial invalid-reason guard. The stale-event test confirms aggregate state remains transferring, but it is not a direct assertion that malformed reason values leave both aggregate and event collections unchanged.

## Proposed regression M150-01

Use a fresh store and valid reserved grant for each subtest. Invoke cancellation with otherwise-valid `grant_id` and `now_ms`, varying only `reason` across:

- `None`, integer `1`, boolean `True`, and empty list `[]`;
- empty string `""` and whitespace-only string `"  "`.

For each invalid value:
1. Snapshot `store.release_grants` and `store.release_grant_events`.
2. Assert exact `ReceiptConflict` type and message `release cancellation requires a reason`.
3. Assert both snapshots remain unchanged.

Retain existing valid cancellation, same-reason replay, completed-state rejection, and event-time controls. A fresh fixture per subtest prevents one case from affecting another.

## Boundaries

- Do not infer a maximum reason length, normalization rule, canonical vocabulary, or stronger audit semantics.
- Do not alter grant identity, cancellation state transitions, event-time ordering, retry/replay behavior, or completed-transfer policy.
- Snapshot assertions prove only this synchronous in-memory model's aggregate/event non-mutation on the rejected call. They do not prove durable transactions, concurrency safety, authenticated user intent, or provider cancellation.
- This is distinct from Unit 149's dispatch-context optional idempotency-token guard: it covers a different public API and a cancellation-specific required-reason predicate.

## Status

- Unit 150: DONE (audit/design only).
- Source/test edits: none.
- Tests, CI, browser, runtime, provider, host, and device validation: NOT RUN.
- G2 implementation remains unauthorized; WP-08/WP-09 remain BLOCKED.
- Issue #1 remains OPEN; all seven acceptance criteria remain unchecked.
- Next: Unit 151, exact-head public-helper inventory; avoid M135–M150.
