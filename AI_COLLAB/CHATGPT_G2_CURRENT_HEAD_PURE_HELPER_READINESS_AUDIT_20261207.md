# G2 — current-head pure contract helper readiness audit

**Unit:** 134  
**Date:** 2026-12-07  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `2c24e1d0967c7a0ddcea36f9930b7d7e9697a1ea`  
**Disposition:** source/test traceability refresh only. G2 implementation remains NOT AUTHORIZED / NOT STARTED; tests NOT RUN.

## Executive result

The live backlog's first unfinished gate is **G2 — pure contract helpers**. The earlier WP-02 inventory (Unit 123) was an inventory deliverable, not implementation or test execution. This unit re-fetched the active helper and test modules at the current branch and confirmed that the source/test blob pins catalogued in Unit 123 remain unchanged. The current tree contains 24 Python files under `scripts/`, including the helper/model suites listed below.

G2 can progress with precise source/test mapping and classification of independent validation gaps. The backlog expressly says implementation needs authorization. No source or test edits, schema changes, test runs, CI, runtime/provider/store/device actions or spend are authorized or claimed here.

**Namespace caution:** gate **G2** (pure contract helpers) is not the older patch-gap label **G-02** (OutputBudget cap validation). They are distinct labels. The G-01/G-02/G-03/G-07/G-08 recommendations in the consolidated owner patch packet remain unapproved and are not permission to implement.

## Current source/test pins

All listed files were fetched from the reviewed branch. Their blob IDs match the Unit 123 inventory where a prior pin existed.

| Area | Current source blob | Current test blob | Existing coverage focus |
|---|---|---|---|
| Request manifest | `request_manifest.py` `134546e1927d8e3c356f29ccc7351f81a9872cc4` | `test_request_manifest.py` `e58becceed4445ae8ab973346a58f4829f7e8daa` | Deterministic source/input digests, order-sensitive inputs, unsafe nested name rejection, source-text omission |
| Manifest/receipt binding | `result_receipts.py` `fb35c47e5b423f2b56b6631095b24a595b0a8a18` | `test_request_manifest_receipt.py` `e89733c21c4ed0214d26b3b7e25c2b31e50a71b7` | Optional digest compatibility, manifest binding, changed source and malformed digest |
| Report formatting | `report_contract.py` `a897c2b1f7591ce76c3dc6a02c0dff4ba77d3205` | `test_report_contract.py` `94769a987c4981e20f423b400e01b3eeae8dde78` | Verdict baseline, simulation disclosure, bounded/safe text, output states and manifest digest |
| Report manifest field | `request_manifest.py` same pin above | `test_report_fields.py` `645ccc22d9f399bdba776dcbae68bc3079ddb8b7` | Digest-only report field and source exclusion |
| Typed execution projection | `execution_projection.py` `f32237c8c5ee5d62b0416b3dd867515ce567c21b` | `test_execution_projection.py` `cbd756cce1bc42a6aab0d5c48d8fac6f56cce7c1` | Literal scalar validation, attempt/provenance checks, child/wrapper distinction, contradictory evidence |
| Event journal | `event_journal.py` `e64d18be2821a595fa417c1d61a15e6d7674cb8b` | `test_event_journal.py` `d30d95e2b9ea0e994f286903777f9bde17d07300` | Scoped event replay/conflict, fencing, timestamps, immutable byte snapshots |
| Receipts/artifacts/release model | `result_receipts.py` same pin above | `test_result_receipts.py` `5ddf77b52c3e8419c13e99210a327e0a87d3405e` | In-memory revisions, evidence/artifact pairing, caller-supplied authorization, grant lifecycle |
| Dispatch reconciliation | `dispatch_reconciliation.py` `165d141bc6ab47ad9d19d1ba537ab0e3e39aa16d` | `test_dispatch_reconciliation.py` `7bcfa95c5a077b3a5d31825f0db73f593ac4d6a9` | Pure decisions for ambiguous provider acknowledgement and retry conditions |
| Fake coordinator/outbox | `fake_coordinator.py` `6d1b82b911a46963d571f1b78d5e64eaa816df72`; `fake_outbox.py` `bc31c2c241ce898374cbb145963e9fd12150c194` | `test_fake_coordinator.py` `bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271`; `test_fake_outbox.py` `a99bf56978931af92f8823b6301cdd1ca195cf00` | Sequential in-memory reservation, fencing, crash hooks, reconciliation and projections |
| Release grant conformance model | `release_grant_conformance.py` `8d41c2052570383eb9388a81fd8d16e38d43dc62` | `test_release_grant_conformance.py` `3764e975b2bee7a0d16e777f9f7fdbf9106015da` | Model-only CAS, grant identity, authorization snapshots, worker fencing, event/outbox parity |

The source pins are not a test-run record. No test command was executed in this unit, and no reproducible test result is asserted.

## G2 gap classification

### A. Candidate pure validation/test specifications

These can be described without selecting a provider or persistence technology. They are proposals only; implementation still requires explicit authorization.

1. **Cross-module scalar matrix:** map bool-versus-int, exact boolean, positive/nonnegative integer, blank string, malformed digest and invalid nested-container handling across each public helper. Existing coverage is distributed rather than a single contract matrix.
2. **Manifest input structure:** current tests establish digest determinism and order sensitivity, but do not fully specify malformed tuple/record shapes, duplicate logical names, Unicode/case normalization or cross-platform filename policy. Do not invent canonicalization or duplicate-name semantics.
3. **Report metadata flags:** `format_report` currently truthiness-coerces `simulated`, `stdout_truncated`, `stderr_truncated` and related truncation flags. A string such as `"false"` is truthy. Tests do not establish an exact-type policy for these metadata fields. Any stricter behavior needs a stated contract and authorized change; do not silently alter report compatibility.
4. **Duration boundaries:** the formatter accepts nonnegative integer/float values (excluding bool), but does not explicitly reject non-finite floats. A finite-number rule is a candidate contract question, not an established owner-approved change.
5. **Mutation-on-rejection:** expand targeted tests only where a helper accepts mutable/nested input and a failure might partially mutate internal state. Existing journal/receipt tests already cover important byte snapshots, immutable revisions and no-mutation model cases; avoid duplicate fixtures.

### B. Keep BLOCKED by owner decisions or external boundaries

- **D-01/D-02:** do not alter verdict mapping for runtime limits, provider failure or missing child terminal evidence. Existing tests describe current model behavior; they do not close owner decisions.
- **D-03:** do not freeze a universal required-output or partial-capture rule. Per-CASE output requirements remain unresolved.
- **D-04:** do not freeze the production event identity tuple, tenant/source authority, sequence collision or restore semantics. EventJournal's in-memory `(source, event_id)` scope and caller-supplied producer value do not authenticate tenant/source.
- **D-05/D-06/D-08:** dispatch policy binding, durable reservation/recovery and durable report history need selected actual boundaries and evidence; fake coordinator/outbox tests cannot close them.
- **D-07/D-INT-05:** release authorization, object-store/HTTP behavior and artifact/report provenance require separate owner semantics and real boundary proof.
- **Expiry:** exact `now < expires`, `now == expires`, `now > expires` behavior and authoritative clock semantics must not be guessed from caller-supplied timestamps.
- **Schema versioning:** adding a version field or changing digest serialization alters identity/fingerprint compatibility. No schema-version migration or new digest format is authorized by this audit.

## What current tests do and do not establish

- Request-manifest tests establish deterministic digest behavior for the tested fixtures; they do not settle duplicate-name or canonical filename semantics.
- Execution projection tests establish pure projection behavior for supplied typed observations; they do not authenticate their producer.
- Journal tests establish sequential in-memory replay/quarantine and immutable-byte behavior; they do not establish tenant authentication, process-restart restore or cross-process uniqueness.
- Receipt/release tests establish in-memory predicates and model transitions; authorization remains caller-supplied and history is not durable.
- Dispatch/fake coordinator/outbox tests establish model branches and call-order behavior; they do not prove actual provider idempotency, dispatch policy, persistent recovery or cleanup.
- Release-grant conformance tests establish a reference-model transition sequence; they do not prove a database transaction, distributed CAS or durable outbox.

## Recommended next G2 sequence

1. Keep the exact source/test pin table as the baseline for any later authorized patch.
2. Prepare a compact test-only delta matrix for settled scalar/type validation gaps, with one fixture per behavior and explicit no-mutation assertions where applicable.
3. Keep manifest schema-version, duplicate-name/path normalization and expiry-clock choices as decision questions; do not encode one option.
4. Keep D-01..D-04-dependent projection/event expectations blocked.
5. Before any source/test patch, obtain explicit owner authorization for exact helper(s), behavior, branch and test scope. The unapproved G-01/G-02/G-03/G-07/G-08 patch proposals do not supply that authorization.
6. When authorized, record exact command, interpreter/environment, full output summary, exit code and tested commit SHA. Until then, test execution remains NOT RUN.

## Evidence and disposition

- **VERIFIED (source inspection):** current branch HEAD and blob pins listed above; test/source contents were fetched through GitHub.
- **INFERRED:** gaps identified from absent explicit test vectors and current helper behavior.
- **UNKNOWN / OPEN:** exact schema-version, duplicate-name/path normalization, finite-duration, expiry-clock and strict metadata-boolean contracts; owner choices D-01..D-04.
- **NOT RUN:** all tests, CI, provider/store/API/device integration, browser/runtime work and canonical acceptance.

**Unit 134 result:** current-head traceability refreshed; G2 remains NOT STARTED (implementation) / NOT RUN. No source/test files changed and no implementation authority inferred.
