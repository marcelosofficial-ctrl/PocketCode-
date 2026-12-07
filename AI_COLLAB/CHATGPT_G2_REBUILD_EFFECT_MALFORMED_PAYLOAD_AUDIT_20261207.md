# Unit 155 — FakeCoordinator.rebuild_effect malformed payload audit

Date: 2026-12-07  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Base HEAD: `13d940e0cb7e89cf07b165bd2c5d52a0ff785da3`  
Classification: exact-head source/test inventory; design proposal only

## Scope and exact pins

This audit covers the separate read-model reconstruction helper `FakeCoordinator.rebuild_effect(effect_id)`. It does not repeat Units 153–154, which covered report-state and verdict projection methods.

- `scripts/fake_coordinator.py`: `6d1b82b911a46963d571f1b78d5e64eaa816df72`
- `scripts/test_fake_coordinator.py`: `bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271`
- Supporting `EventJournal.append`: `scripts/event_journal.py` `e64d18be2821a595fa417c1d61a15e6d7674cb8b`

## Current behavior (VERIFIED by source inspection)

1. `rebuild_effect` selects accepted journal events for the current outbox reservation's effect/attempt.
2. Invalid UTF-8 or invalid JSON is skipped. However, after successful JSON decoding, every decoded value is appended to `matching` without checking that it is an object.
3. The projection loop calls `payload.get("kind")`. A valid JSON array, string, number, boolean or null therefore raises `AttributeError` because it has no `get` method.
4. A JSON object whose `kind` is a list or object reaches `kind in {"dispatch_acknowledged", "provider_acceptance_reconciled"}` and can raise `TypeError` because the decoded value is unhashable.
5. The later `has_claim`/state-gap checks also call `payload.get`, so the unguarded assumption applies beyond the initial state-projection loop.
6. The journal append boundary accepts immutable non-empty payload bytes and does not enforce this coordinator read-model schema for fenced events. The normal coordinator writers emit object payloads, but a raw accepted event through the public journal interface can reach the reconstruction helper.

This is a source-level control-flow finding, not a runtime reproduction. It does not establish that ordinary coordinator-produced events are malformed.

## Existing coverage

The suite tests deterministic rebuilds, quarantined duplicate conflicts being excluded, and invalid/non-object payload handling in `project_attempt_verdict`. The non-object test appends `b"[]"` and calls the verdict projector, not `rebuild_effect`. No direct malformed-payload regression was identified for `rebuild_effect`.

Units 153 and 154 found related malformed-shape assumptions in two other projection methods. This unit is distinct: it concerns read-model reconstruction and its event-state/gap logic.

## Owner-gated proposal M155-01

Add direct tests that append accepted, effect/attempt-bound JSON payloads through the existing journal interface and invoke `rebuild_effect`:

- top-level JSON array, string, number, boolean and null;
- object with `kind` as an array and as an object;
- controls for an ordinary valid object event, invalid JSON (currently skipped), deterministic repeated rebuild, and quarantined conflicts remaining excluded.

The minimum robustness objective is that malformed accepted payloads cannot crash the read-model rebuild or fabricate a dispatch/acknowledgement/retry state. Exact handling (skip versus explicit incomplete/unknown projection), reason/diagnostic surface, and whether validation belongs at append time are contract decisions. This audit does not choose among them. Preserve valid event ordering, fence comparisons, recovery-gap states and outbox recovery authority.

## Exclusions and status

No changes to event authentication, producer trust, tenant isolation, journal durability, event sequence/fence semantics, outbox transition policy, provider reconciliation, verdict/report projection, receipt policy, or host/runtime behavior. No source/test edits, tests, CI, browser, runtime, device, provider, deployment or spend.

G2 remains design-only and implementation unauthorized. WP-09 remains BLOCKED. Issue #1 remains OPEN; this audit satisfies none of its acceptance criteria.

## Resume

Unit 155 is complete as a documentation/source-inspection unit. Next: Unit 156, continue exact-head public-helper inventory without duplicating Units 135–155. Refresh branch, continuity docs, Issue #1 and comments first.
