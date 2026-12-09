# G2 — FakeOutboxStore.mark_terminal transition coverage audit

**Unit:** 187  
**Date:** 2026-12-09  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed source HEAD:** `3566b350e8c56cb7e47fa4a6410a972d88bfd4cc`  
**Disposition:** exact-head source/test inventory only. No G2 source/test edits or tests were run.

## Exact pins and scope

| File | Blob |
|---|---|
| `scripts/fake_outbox.py` | `bc31c2c241ce898374cbb145963e9fd12150c194` |
| `scripts/test_fake_outbox.py` | `a99bf56978931af92f8823b6301cdd1ca195cf00` |

This isolates `FakeOutboxStore.mark_terminal(effect_id, attempt_id=None)`; it does not repeat U169 acknowledgement lease/time validation, U172–173 release-grant helpers, U179 journal fencing, or U186 coordinator observation-lease validation.

## Verified current behavior

The method resolves the record through `get(effect_id, attempt_id)`. It accepts only `acknowledged`, `pending`, and `retry_authorized`. Every other state raises `OutboxConflict("only acknowledged or reconciled-pending attempts can close")` before assignment. An accepted record is replaced under its exact `(effect_id, reservation.attempt_id)` key with state `terminal`, clearing `lease_owner` and `lease_expires_at`; other record fields are preserved by dataclass `replace`.

Relevant state producers in the same pinned store:
- `pending` is the initial reservation state and can also result from safe pre-send lease recovery.
- `acknowledged` follows dispatch acknowledgement or authoritative found reconciliation.
- `retry_authorized` follows accepted exact-identity authoritative final absence.

The method does not itself authorize a new attempt. `reserve(..., new_attempt_authorized=True)` separately requires terminal state and explicit authorization.

## Existing test coverage

The focused `test_fake_outbox.py` suite has exactly one direct `mark_terminal()` call: `test_effect_id_new_attempt_requires_terminal_and_explicit_authorization`. It calls the method on the initial `pending` record and then proves that a new attempt still requires explicit authorization. It does not assert the resulting terminal record or the fields cleared by the transition.

The focused coordinator test file has no direct `mark_terminal()` call. The outbox suite does not directly exercise the other accepted states (`acknowledged`, `retry_authorized`) or rejection from `leased`, `dispatching`, `reconciling`, and already-`terminal` records. It also lacks a before/after record snapshot around rejected transitions.

This is a test-coverage observation, not a demonstrated source defect. The allowlist and mutation order are explicit in the pinned implementation. The audit does not assert that states beyond the current source allowlist must be accepted.

## Proposed test-only delta (owner-gated)

**M187-01 — terminal-transition allowlist and atomicity matrix.**

If G2 test changes are later authorized:

1. Retain the existing pending-to-terminal/new-attempt authorization control, but assert terminal state and unchanged identity/reservation fields.
2. Add positive cases for acknowledged and retry-authorized records. Assert terminal state and clearing of `lease_owner` and `lease_expires_at`; avoid unrelated timestamp assertions.
3. Add rejected-state cases for leased, dispatching, reconciling and terminal records. Snapshot the complete immutable record, assert `OutboxConflict`, and compare the record after rejection.
4. Keep fixture transitions explicit so each test proves the state supplied to `mark_terminal()`.

Do not change the accepted-state allowlist, exception class/message, attempt selection, record schema, or new-attempt authorization rule. Do not add automatic terminalization, infer provider completion, or reinterpret terminal as durable external delivery. `get()` identity/default-attempt behavior is outside this audit and has separate coverage work.

## Disposition

- **VERIFIED:** exact source/test blobs, method body, allowlist, replacement and two lease-field clears.
- **VERIFIED:** one direct focused-test call on initial pending; no direct call in coordinator tests.
- **INFERRED:** accepted-state and rejected-state snapshot cases would strengthen the transition contract.
- **OPEN / OWNER-GATED:** M187-01; no G2 test implementation authorization.
- **NOT RUN:** Python tests, CI, runtime, integration, browser, provider, host or device checks.
- **UNCHANGED:** Issue #1 OPEN with seven unchecked criteria; WP-09 BLOCKED. No provider, persistence, trust, execution-host or product-policy decision is made.

**Unit 187 complete.** Next: Unit 188, refresh the queue and choose the next distinct public-helper/checker gap.
