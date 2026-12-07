# Unit 156 — EventJournal.receipt_snapshot identity guard audit

Date: 2026-12-07  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Base HEAD: `81eb79ce458d7806fbf2680e1a98c7981e19c9ff`  
Classification: exact-head source/test inventory; design proposal only

## Scope and pins

Public helper: `EventJournal.receipt_snapshot(effect_id, attempt_id)`.

- `scripts/event_journal.py`: `e64d18be2821a595fa417c1d61a15e6d7674cb8b`
- `scripts/test_event_journal.py`: `d30d95e2b9ea0e994f286903777f9bde17d07300`

## Current behavior (VERIFIED by source inspection)

The helper first applies the shared `_nonempty` predicate to both identity fields. Each must be a string whose trimmed value is non-empty. Otherwise it raises `ValueError("receipt snapshot requires effect and attempt identity")` before reading conflict entries or constructing a snapshot.

For valid identities, it returns a frozen `JournalReceiptSnapshot` containing the exact supplied effect/attempt identifiers, current global observation and accepted-event high-water marks, and an immutable tuple of quarantined-conflict sequence numbers scoped to that exact effect/attempt. The snapshot carries a private module seal used by receipt validation.

This is an in-memory model snapshot; it does not establish durable consistency or a security boundary.

## Existing coverage

The journal suite covers snapshot values before/after accepted and quarantined appends, immutable earlier snapshots, attempt-scoped conflict references, and ordering around fence advancement/append. Receipt-store tests cover immutable snapshots, scoped conflict references and rejection of caller-supplied/detached journal values.

No direct test was identified for `receipt_snapshot` rejecting malformed effect/attempt identity arguments. Existing append identity tests exercise a different public method and do not directly prove this snapshot-helper guard.

## Owner-gated proposal M156-01

Add a focused direct test matrix for each identity position:

- `None`, empty string and whitespace-only string;
- integer, boolean and a container value;
- a valid effect with invalid attempt, and invalid effect with valid attempt.

Assert the exact `ValueError` message. Snapshot-related journal state (events, conflicts and high-water marks) should remain unchanged. Retain a valid identity control proving the helper returns the expected effect/attempt scope and watermark/conflict fields. Avoid introducing normalization: the current helper checks trimmed non-emptiness but preserves the original valid string value.

This proposal tests the current guard; it does not change identity policy or prescribe canonicalization.

## Exclusions and status

No changes to snapshot sealing, global watermark semantics, attempt-scoped conflict filtering, event append/fence ordering, receipt versioning, authentication, durability, concurrency, or tenant isolation. No source/test edits, tests, CI, browser, runtime, device, provider, deployment or spend.

G2 remains design-only and implementation unauthorized. WP-09 remains BLOCKED. Issue #1 remains OPEN and this audit satisfies none of its acceptance criteria.

## Resume

Unit 156 is complete as a documentation/source-inspection unit. Next: Unit 157, continue exact-head public-helper inventory without duplicating Units 135–156. Refresh branch, continuity documents, Issue #1 and comments first.
