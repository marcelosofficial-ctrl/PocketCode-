# Issue #1 — T2 model-only test derivation

Date: 2026-12-14
Repository: `marcelosofficial-ctrl/PocketCode-`
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`
Authority: owner authorized model-only derivation for T1–T7 and the T9 extension, one unit per pass. T2 only. No test edits or execution.

## 1. Governing owner decision

D-INT-02 = **A**: an explicitly authorized rerun is a new attempt under the same command and effect; authorization is typed and identities are coordinator-allocated. Transport redelivery is not a rerun.

This report treats that selection as the normative model direction. It does not claim that the decision was posted as an Issue #1 comment, that a coordinator exists in production, or that any runtime/provider operation is implemented.

## 2. Source baseline and scope

T1 preserved these exact source pins:
- `scripts/request_manifest.py` — blob `134546e1927d8e3c356f29ccc7351f81a9872cc4`
- `scripts/test_request_manifest.py` — blob `e58becceed4445ae8ab973346a58f4829f7e8daa`

The request-manifest builder currently derives content digests but exposes no first-class coordinator attempt/authorization contract. Its five tests remain unchanged. T2 is therefore a model-level derivation over the selected D-INT-02A semantics, not a claim that current source enforces the assertions below.

## 3. Identity model

Keep these identities distinct:

| Identity | Meaning | Required relationship |
|---|---|---|
| Command identity | Stable identity of the logical command being requested | Unchanged by an authorized rerun |
| Effect identity | Stable identity of the logical effect/side-effect being requested | Unchanged by an authorized rerun |
| Attempt identity | One coordinator-created execution attempt | Fresh for every authorized rerun |
| Authorization identity | Typed, explicit authorization permitting the rerun | Bound to the exact command/effect and the new attempt |
| Delivery identity | One transport delivery/redelivery observation | Does not create a new attempt by itself |

No concrete field names, identifier format, UUID/version policy, persistence layout, or byte serialization are selected here.

## 4. T2 assertion derivation

| ID | Model assertion | Derivation status |
|---|---|---|
| T2-A | An initial accepted dispatch has one coordinator-allocated attempt identity bound to its command and effect. | DERIVABLE |
| T2-B | An explicitly authorized rerun retains the same command identity and effect identity but receives a fresh attempt identity. | DERIVABLE from D-INT-02A |
| T2-C | The rerun authorization is typed and bound to the exact command/effect pair and the newly allocated attempt; a generic boolean or unscoped approval is insufficient. | DERIVABLE at invariant level; type vocabulary not selected |
| T2-D | Transport redelivery of an already accepted dispatch preserves the existing attempt identity and does not allocate a new attempt. | DERIVABLE from D-INT-02A |
| T2-E | Replaying the same authorization cannot create multiple distinct attempts; authorization consumption/idempotency must be coordinator-controlled. | SAFE REQUIRED INVARIANT; exact replay policy/atomicity mechanism not specified |
| T2-F | An authorization for one command/effect cannot authorize a rerun of another command/effect. | DERIVABLE from exact binding requirement |
| T2-G | Missing, ambiguous, stale, mismatched or unverifiable authorization cannot be interpreted as permission to rerun. | FAIL-CLOSED MODEL REQUIREMENT |
| T2-H | A new attempt does not erase or overwrite prior attempt history; each attempt remains separately attributable to the same logical command/effect. | DERIVABLE from distinct attempt identity; retention details unresolved |
| T2-I | Delivery retries, acknowledgements and transport duplicate suppression are separate from coordinator authorization and attempt creation. | DERIVABLE boundary; transport protocol unspecified |
| T2-J | Attempt allocation and authorization binding must be observed as one coherent coordinator decision; partial allocation must not leave an apparently authorized orphan attempt. | REQUIRED MODEL INVARIANT; atomicity implementation unselected |

## 5. Minimal abstract scenario matrix

1. **Initial dispatch:** coordinator allocates attempt A1; command C and effect E are bound to A1.
2. **Transport redelivery:** same dispatch is delivered again; identity remains (C, E, A1); no A2 is created.
3. **Authorized rerun:** valid typed authorization for (C, E) is accepted; coordinator allocates A2; command/effect remain C/E; A1 remains historical.
4. **Duplicate authorization replay:** replaying the same authorization does not silently allocate A3.
5. **Wrong-command authorization:** authorization for (C1, E1) presented for (C2, E2) is rejected.
6. **Missing/unknown authorization:** rerun request is blocked or UNKNOWN; no attempt is presumed authorized.
7. **Concurrent duplicate rerun requests:** at most one accepted allocation per authorization identity; exact concurrency and storage proof remain unspecified.
8. **Late delivery from A1 after A2 exists:** delivery remains attributable to A1 and cannot be relabelled as A2 or implicitly restore A1 as current.
9. **Failed A2:** failure does not itself authorize another rerun; a further attempt requires a separate explicit authorization under D-INT-02A.

These are abstract expected outcomes, not executable test cases or verified implementation behavior.

## 6. Deliberately unresolved details

The available T1 packet/report does not provide a recovered approved concrete D-INT-02A schema. This pass does not invent:
- command/effect/attempt/authorization/delivery field names or wire representation;
- identifier entropy, uniqueness scope, collision handling or ordering;
- authorization enum names, issuer/authentication claims, expiry or revocation semantics;
- whether authorization is single-use, and the exact idempotency key/consumption record;
- transactional storage, crash recovery, locking or distributed atomicity strategy;
- retry/acknowledgement protocol, retention period or report-v2 representation; or
- literal golden vectors, serialized fixtures or digest constants.

The coordinator is a model boundary, not evidence of a production coordinator. These unknowns must be resolved from the approved packet before byte-level vectors or implementation tests are authored.

## 7. Disposition

- **T2:** MODEL-ONLY DERIVATION RECORDED; abstract identity and authorization invariants plus nine scenarios are specified.
- **Tests / CI:** NOT RUN and not authorized for this track.
- **Source / tests:** UNCHANGED.
- **Issue #1:** OPEN; seven acceptance criteria remain unchecked.
- **T8:** unauthorized; D-INT-04 4C remains deferred.
- **U244:** paused backlog, not completed or discarded.
- **Provider/runtime/host/deployment/spend:** NOT performed.

**Next authorized unit:** T3 model-only derivation, preserving the same boundary between selected invariants and unresolved wire/schema details.
