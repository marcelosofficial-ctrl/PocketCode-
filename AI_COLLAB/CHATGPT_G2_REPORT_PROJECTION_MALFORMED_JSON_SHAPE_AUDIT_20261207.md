# Unit 153 — FakeCoordinator report-projection malformed JSON shape audit

Date: 2026-12-07  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Base HEAD: `1bafa545ab5185fad56731dfbe57b70ec929249b`  
Classification: exact-head source/test inventory; design proposal only

## Scope and pinned files

This pass continues the G2 public-helper inventory without repeating Units 135–152. It examines only `FakeCoordinator.project_attempt_report_state(effect_id, attempt_id)`, the report-state projection path.

- `scripts/fake_coordinator.py`: `6d1b82b911a46963d571f1b78d5e64eaa816df72`
- `scripts/test_fake_coordinator.py`: `bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271`
- Supporting append boundary: `scripts/event_journal.py` `e64d18be2821a595fa417c1d61a15e6d7674cb8b`

## Current source behavior (VERIFIED by source inspection)

1. The projection selects accepted journal events matching the requested effect and attempt, ordered by journal sequence.
2. It decodes each payload as JSON and returns `unknown/unknown` with `accepted_event_payload_invalid` for invalid UTF-8/JSON, or `accepted_event_payload_not_object` for a non-object JSON value.
3. For object payloads, it reads `kind` and evaluates membership in a set of two strings: `collection_observation` and `cleanup_observation`. Unknown hashable kinds are ignored.
4. Matching report observations must carry the current outbox fence and the expected producer label (`trusted_collector` or `trusted_cleanup`); otherwise a reason is accumulated and the event is skipped.
5. The selected `state` values are accumulated. A single hashable state outside the allowed collection/cleanup sets projects to `unknown`; multiple observations also project to `unknown` with a reconciliation reason.
6. The public `EventJournal.append` validates producer/source, event identity, timestamps, fencing and non-empty immutable bytes. For fenced events it does not validate JSON object shape or report `kind`/`state` schema. Therefore JSON-valid arrays/objects nested in these fields can be accepted as journal payload bytes and reach the projection.

## Narrow gap

JSON arrays and objects decode to unhashable Python values. In the current projection:

- An object payload with `kind: []` or `kind: {}` reaches `kind not in {...}` and raises `TypeError`, rather than returning a fail-closed report projection.
- A correctly labelled, current-fence collection observation with `state: []` or `state: {}` is appended to the collection list, then raises `TypeError` at `collection[0] in {...}`.
- The equivalent cleanup observation reaches the corresponding cleanup-state membership expression and can raise the same exception.

This is a source-level control-flow finding, not a runtime reproduction. No test or executable validation was run.

## Existing test coverage and boundary

The exact-head suite covers valid degraded collection, multiple collection observations, receipt rejection of unobserved collection/cleanup claims, and a non-object payload through `project_attempt_verdict`. The focused report-state tests use the validated `record_collection_observation`/`record_cleanup_observation` entry points, which reject unknown hashable states before journaling. No direct test was identified for JSON-valid unhashable `kind` or `state` values reaching `project_attempt_report_state`.

The non-object-payload verdict test does not cover this report-state helper. The normal recording methods' validation does not establish safety for accepted journal payloads written through the journal's public append interface.

## Owner-gated proposal M153-01

Add focused tests that append JSON-encoded malformed report payloads through the existing journal interface with the current fence and authorized producer, then call `project_attempt_report_state` directly:

- `kind` as an empty list and an object;
- collection `state` as an empty list and an object;
- cleanup `state` as an empty list and an object;
- retain controls for unknown hashable kind/state values, valid collection/cleanup states, stale fences and multiple observations.

The minimum robustness objective is that these malformed JSON shapes do not escape as `TypeError` and do not become a positive collection/cleanup claim. The precise reason tuple and whether malformed report payloads should be ignored, projected as unknown with a reason, or rejected at an earlier boundary are contract choices; this audit does not select among them. Keep the change local to report-state projection unless the owner separately approves a journal-wide schema policy.

## Explicit exclusions

No changes or conclusions about journal authentication, producer trust, tenant isolation, durability, sequence/fence semantics, report-v2, lifecycle/verdict projection, receipt policy, schema versioning, or provider/host behavior. No source/test edits, tests, CI, browser, runtime, device, provider, deployment or spend.

G2 remains design-only and implementation unauthorized. WP-09 remains BLOCKED. Issue #1 remains OPEN; this audit does not satisfy any of its acceptance criteria.

## Resume

Unit 153 is complete as a documentation/source-inspection unit. Next: Unit 154, continue exact-head public-helper inventory and avoid duplicating Units 135–153. Refresh branch, active continuity files, issue and comments before proceeding.
