# G2 — mark_outbox_delivered() identity-guard audit

Date: 2026-12-08  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Audited HEAD: `be78bdbba8a7df5bf261d3905ea778cebf65a9dc`  
Status: DONE — exact-head source/test inventory only.

## Scope and exact pins

Unit 173 examines `ReleaseGrantContractModel.mark_outbox_delivered(source, event_id)`. This is distinct from Unit 172's worker-lease token audit, Unit 169's FakeOutboxStore acknowledgement guard, and Unit 167's public collection snapshot audit.

| File | Blob SHA |
|---|---|
| `scripts/release_grant_conformance.py` | `8d41c2052570383eb9388a81fd8d16e38d43dc62` |
| `scripts/test_release_grant_conformance.py` | `3764e975b2bee7a0d16e777f9f7fdbf9106015da` |

## Current source behavior

The helper builds `identity = (source, event_id)`, performs `self.outbox.get(identity)`, raises `ContractConflict("outbox event not found")` if absent, and otherwise replaces the item with `OutboxItem(item.event, True)`.

There is no explicit type/nonblank validation before tuple construction or dictionary lookup. A list/dict supplied for either component is unhashable and can cause an incidental `TypeError`. Hashable malformed values (for example `None`, integers, or blank strings) proceed to lookup and ordinarily take the unknown-identity `ContractConflict` path. This distinction is inferred directly from Python tuple/dict behavior and the source; no runtime reproduction was performed.

The event model's own `GrantEvent` dataclass annotates `source` and `event_id` as strings. `_make_event()` emits the fixed source `urn:pocketcode:release-grants` and a deterministic `{grant_id}:v{version}` event ID. `consume_event()` performs explicit envelope/type validation, demonstrating that malformed external event inputs are handled deliberately elsewhere. It does not establish the desired public error contract for this delivery helper.

## Existing focused coverage

- `test_outbox_delivery_is_idempotent_and_preserves_event` proves first delivery marks the item delivered, preserves the event in both maps, and repeated delivery is idempotent.
- `test_outbox_delivery_rejects_unknown_identity_without_mutation` proves a well-formed but absent identity raises the expected `ContractConflict` and leaves the outbox unchanged.
- No direct malformed `source`/`event_id` type or blank-value matrix exists for this helper.
- Existing tests do not snapshot both `outbox` and `events` across malformed identity rejection.

## Proposed delta — M173-01 (owner-gated)

Add table-driven tests for malformed identity components, independently varying `source` and `event_id`:

- Unhashable list and dictionary values, plus hashable non-string values such as `None` and integers.
- Empty and whitespace-only strings.
- Snapshot both `outbox` and `events` before each rejected call and assert both remain byte-for-byte/equality unchanged.
- Keep controls for a valid generated identity, a valid but unknown identity, and repeated delivery of an already-delivered item.

Before implementing, the owner must decide the intended contract: require nonblank strings only, require the exact canonical source as well, and which exception/message malformed inputs should receive. The source/event identity namespace may be deliberately generic in a future model, so this audit does not silently hardcode the current generated source as an API restriction. A reasonable candidate is a controlled `ContractConflict` for invalid identity, but this remains a proposal, not an established contract.

No implementation, coercion, normalization, event schema change or mutation semantics change is authorized by this audit.

## Verification and boundaries

- **VERIFIED:** active branch HEAD and exact source/test blob pins fetched from GitHub.
- **VERIFIED:** source and adjacent test bodies inspected; existing delivery controls identified.
- **INFERRED:** incidental TypeError for unhashable tuple components from dictionary lookup semantics; not executed.
- **PROPOSED / OWNER-GATED:** M173-01.
- **NOT RUN:** tests, CI, runtime, integration, browser, provider, host, device or canonical acceptance.
- **NONE:** source/test edits; G2 implementation remains unauthorized.

Issue #1 remains OPEN with seven unchecked acceptance criteria and zero comments. WP-09 remains BLOCKED. No durable outbox, external delivery transport, authenticated event source or production guarantee is established.

## Resume

Unit 173 DONE. Next: Unit 174, continue exact-head public-helper inventory without duplicating M135–M173. Refresh branch, continuity files and Issue #1 before selecting a distinct uncovered gap.
