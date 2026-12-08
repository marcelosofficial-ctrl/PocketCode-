# Unit 179 — EventJournal.advance_fence identity and rejection atomicity audit

**Status:** DONE — exact-head source/test audit only  
**Date:** 2026-12-08  
**Branch / audited source HEAD:** `pocketcode-ai-workflow-director-research-2026-10-28` / `8afb0e43767865762ae16e883408e0ae3f35cce5`

## Scope and exact pins

This pass examines the public `EventJournal.advance_fence(effect_id, attempt_id, fence)` entry point. It is distinct from Unit 145's `append(require_fence=...)` literal-boolean guard and Units 156/166's receipt/public-collection snapshots. No G2 source or test edits are authorized.

- `scripts/event_journal.py`: `e64d18be2821a595fa417c1d61a15e6d7674cb8b`
- `scripts/test_event_journal.py`: `d30d95e2b9ea0e994f286903777f9bde17d07300`

## Verified current behavior

1. `advance_fence` first requires both identity arguments to satisfy `_nonempty`, then requires `fence` to satisfy `_positive_int`.
2. `_nonempty` accepts only strings whose trimmed value is non-empty. `_positive_int` accepts positive integers and excludes booleans.
3. Only after these guards does the helper form the tuple key, read the current fence, require strict increase, and assign the new fence.
4. Invalid identity/fence inputs raise the existing `ValueError("valid effect, attempt and positive fence required")` before dictionary update. A non-increasing valid integer raises `JournalConflict("fence must strictly increase")` before assignment.
5. Focused tests cover strict-increase rejection for repeated, zero, boolean and string fence values. They do not directly call `advance_fence` with invalid effect/attempt identities, nor assert that a rejected update leaves the previously accepted fence unchanged.

## Finding — direct identity and rejection-atomicity cases are missing

**VERIFIED coverage gap:** source guards exist, but the focused tests do not directly exercise the identity guard through this public helper. The strict-increase test checks exception types for rejected fence values but does not follow those failures with a valid successor update to demonstrate that the prior fence remains usable.

This is a test-coverage observation, not evidence that the helper mutates state on rejection. Source order places all guards and the monotonicity check before the sole assignment.

## Bounded regression proposal

**M179-01 — owner-gated:** add focused tests for existing behavior only:

- Table-drive invalid `effect_id` and `attempt_id` values independently: empty string, whitespace-only string, `None`, integer and list. Keep the other identity valid and the fence a valid positive integer. Assert the exact existing `ValueError` type/message.
- After each rejected invalid-input call, establish that a valid identity can still advance from fence 0 to 1. Do not change accepted identity or exception contract.
- Strengthen the existing non-increasing/invalid-fence test by first installing fence 1, trying its existing rejected values (repeated 1, zero, boolean and string), then asserting fence 2 is accepted.
- Retain existing positive and stale-fence controls.

Keep this local to `advance_fence`. Do not add Unicode normalization, case-folding, canonical identifier formats, maximum lengths, new exception types or journal-wide identity policy. Do not infer concurrency or durable fencing guarantees from this in-memory model.

## Boundaries and verification

- Source/test behavior: inspected at exact blob pins above; no tests executed.
- Python tests, CI, browser, runtime, provider, integration, host and device: **NOT RUN**.
- No source, test, runtime, provider, storage, transport, origin or host edits.
- G2 implementation remains unauthorized. M179-01 is a proposal, not permission to implement it.
- Issue #1 remains OPEN with seven unchecked acceptance criteria; this audit does not establish durable fencing or an executable host/runtime adapter.

**Next:** Unit 180 — continue the exact-head public-helper inventory without duplicating M135–M179.
