# Unit 154 — FakeCoordinator verdict-projection malformed JSON shape audit

Date: 2026-12-07  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Base HEAD: `f48ddadfda89dfc6e04d023e98337714477972fd`  
Classification: exact-head source/test inventory; design proposal only

## Scope and pinned files

This pass examines the separate `FakeCoordinator.project_attempt_verdict(effect_id, attempt_id)` path. It does not repeat Unit 153's report-state projection audit.

- `scripts/fake_coordinator.py`: `6d1b82b911a46963d571f1b78d5e64eaa816df72`
- `scripts/test_fake_coordinator.py`: `bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271`
- Supporting `EventJournal.append`: `scripts/event_journal.py` `e64d18be2821a595fa417c1d61a15e6d7674cb8b`
- Supporting pure projection: `scripts/execution_projection.py` `f32237c8c5ee5d62b0416b3dd867515ce567c21b`

## Current behavior (VERIFIED by source inspection)

1. The coordinator selects accepted events for the requested effect/attempt in sequence order, decodes JSON, and returns INCOMPLETE for invalid JSON/UTF-8 or a non-object top-level payload.
2. For object payloads, `kind` is tested for membership in a set of three recognized observation names. JSON arrays and objects decode to unhashable list/dict values, so `kind: []` or `kind: {}` raises `TypeError` at this membership test.
3. A recognized `exit_observation` is converted to an `ExitObservation`, copying `exit_kind` from the payload without validating its type at this boundary.
4. `project_verdict` compares `exit_kind` against known string values. If it is not equal to the earlier scalar cases, it performs set membership for embedded-exit kinds; a list/dict `exit_kind` can therefore raise `TypeError` rather than yield an INCOMPLETE projection.
5. Lifecycle status has an explicit string check in the coordinator projection, and the typed helper validates other observation fields with safe predicates. This audit does not broaden the finding to those guarded fields.
6. The journal append boundary accepts immutable non-empty payload bytes for fenced events without enforcing the coordinator's JSON observation schema. Thus accepted, correctly scoped event bytes can reach these projection paths without using the higher-level record helpers.

These are source-level control-flow findings, not runtime reproductions.

## Existing coverage

The suite covers invalid JSON/non-object top-level payloads, invalid lifecycle status, valid lifecycle progression, valid exit evidence and stale-fence behavior. The non-object test appends `b"[]"` and asserts `accepted_event_payload_not_object`. No direct test was identified for JSON object payloads whose `kind` is an array/object, or for a recognized exit event whose `exit_kind` is an array/object.

Unit 153 separately identified unhashable `kind`/`state` values in `project_attempt_report_state`; this unit is limited to the distinct verdict projection and exit-kind path.

## Owner-gated proposal M154-01

Add direct projection regressions by appending JSON-encoded payloads through the existing journal interface with matching effect/attempt identity, current fence and authorized producer:

- `kind` as an empty list and an object;
- recognized `exit_observation` with `exit_kind` as an empty list and an object;
- retain controls for invalid JSON, non-object payload, unknown hashable kind, valid natural child exit, valid embedded-exit handling and stale-fence observation.

The minimum robustness objective is that malformed JSON shapes do not escape as `TypeError` and cannot yield PASS or FAIL. Exact reason strings and whether malformed event shapes are rejected at append time or represented as INCOMPLETE in projection are contract decisions; this audit does not select them. Keep any future change local to the verdict projection unless the owner separately approves journal-wide schema validation.

## Exclusions and status

No changes to verdict precedence, exit-code rules, event authentication, producer trust, tenant isolation, durability, sequence/fence semantics, lifecycle policy, receipt policy, report-v2 or host/provider behavior. No source/test edits, tests, CI, browser, runtime, device, provider, deployment or spend.

G2 remains design-only; implementation unauthorized. WP-09 remains BLOCKED. Issue #1 remains OPEN and this audit satisfies none of its acceptance criteria.

## Resume

Unit 154 is complete as a documentation/source-inspection unit. Next: Unit 155, continue exact-head public-helper inventory without duplicating Units 135–154. Refresh branch, active continuity files, Issue #1 and comments before work.
