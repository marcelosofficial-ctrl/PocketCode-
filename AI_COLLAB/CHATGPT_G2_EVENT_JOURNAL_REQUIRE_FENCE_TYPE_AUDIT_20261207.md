# G2 EventJournal.append require_fence literal-boolean guard audit

Date: 2026-12-07  
Unit: 145  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed head: `c7fba43b32f622e4d66cd446f11d6de79276037a`

## Exact source pins

- `scripts/event_journal.py` — `e64d18be2821a595fa417c1d61a15e6d7674cb8b`
- `scripts/test_event_journal.py` — `d30d95e2b9ea0e994f286903777f9bde17d07300`

## Verified current behavior

`EventJournal.append` validates producer, event identity/payload and timestamps, then requires `type(require_fence) is bool`; otherwise it raises `ValueError("require_fence must be a literal boolean")` before any event identity lookup or journal sequence/list mutation.

Focused tests exercise `require_fence=False` for the narrowly constrained coordinator reservation event and reject unfenced worker events/wrong reservation kind or scope. They do not directly assert rejection of non-boolean values at the literal-boolean guard.

## Proposed test-only delta M145-01

Add a table-driven test passing `require_fence` values `1`, `0`, `"false"`, `"true"`, `None`, and an empty/non-empty container to otherwise valid `append` calls. For each, assert the exact existing ValueError type/message and verify no accepted events, quarantined conflicts, identity-map effects or sequence advancement occurred. Include a valid literal-`True` control and retain the existing literal-`False` reservation/worker tests.

Place values after otherwise valid arguments so the targeted type guard is reached. Use a fresh journal per subtest to make no-mutation assertions unambiguous.

## Boundaries

- Do not alter the guard, default, fencing semantics, reservation exception, producer/source authorization, sequence allocation or duplicate/quarantine behavior.
- This is an in-memory pure-model regression proposal, not proof of thread/process atomicity, durable append, cryptographic producer authentication or trusted adapter behavior.
- No source/test edits; tests, CI, runtime, provider, browser and device checks NOT RUN.
- G2 remains design-only and implementation unauthorized. Issue #1 remains OPEN with seven unchecked acceptance criteria.

## Resume

Unit 145 DONE as a source/test coverage audit. Next Unit 146: exact-head public-helper inventory, avoid M135–M145 duplicates and recheck active queue/owner gates.
