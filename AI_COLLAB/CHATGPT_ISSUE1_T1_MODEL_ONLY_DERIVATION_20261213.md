# Issue #1 — T1 model-only test derivation

Date: 2026-12-13  
Repository: `marcelosofficial-ctrl/PocketCode-`  
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`  
Reviewed repository checkpoint: `2e2ba27e282a751d7ce1b888654b7fd636438d9c` (U243 completion checkpoint; the current branch file reads below were performed against the named branch).  
Authority: owner authorized model-only derivation for T1–T7 and the T9 extension. This unit derives T1 only. No test edits or execution are authorized.

## 1. Owner decisions now governing this work

The owner explicitly selected:
- **D-INT-01: B** — execution-context manifest with canonical bytes; any `UNAVAILABLE` field in a manifest blocks dispatch.
- **D-INT-02: A** — an explicitly authorized rerun is a new attempt under the same command and effect; authorization is typed and identities are coordinator-allocated. Transport redelivery is not a rerun.
- **D-INT-03: A** — the newest authorized attempt is current; a failure does not restore an older attempt; unknown ordering is `UNKNOWN`.
- **D-INT-04 4A: A** — historical report format 1 remains the compatibility baseline; revision is to be identified read-only.
- **D-INT-04 4B: B** — format 2 is used for incompatible report changes.
- **D-INT-04 4C: DEFER** — acknowledgement is out of scope.
- **D-INT-05: B** — provenance is coordinator-measured, not authenticated; producer remains `UNKNOWN`; read-back and quarantine are required.

These are recorded as owner decisions supplied in the conversation. No claim is made that they were posted as a GitHub Issue #1 comment. Issue #1 remains OPEN.

## 2. Exact source pins and preserved baseline

| File | Blob SHA | Relevant baseline |
|---|---|---|
| `scripts/request_manifest.py` | `134546e1927d8e3c356f29ccc7351f81a9872cc4` | RequestManifest builder and digest chain |
| `scripts/test_request_manifest.py` | `e58becceed4445ae8ab973346a58f4829f7e8daa` | Five existing focused tests |

The existing manifest contains source byte length/SHA-256, ordered input records (logical name, byte length and SHA-256), input-manifest digest and aggregate manifest digest. Current JSON serialization is internal to the Python builder; canonical bytes are not exposed as a first-class contract value. The public view omits source/input contents.

Preserve the five existing tests unchanged:
1. Equivalent source/input bytes produce the same digest; public view does not expose source text.
2. Changed source bytes change source and aggregate digests.
3. Changed input bytes change the input-manifest digest while source digest remains stable.
4. Reversing input order changes the aggregate digest.
5. A slash-containing logical name is rejected.

Also preserve optional receipt-manifest-digest compatibility: omission retains the legacy receipt fingerprint shape. No source/test edits, schema changes, receipt tightening, migration or test execution occurred.

## 3. T1 assertion derivation

The following are **model-level assertions** derived from the owner's selected D-INT-01B direction. They do not assert an unapproved concrete field list or byte grammar.

| ID | Assertion | Derivation status |
|---|---|---|
| T1-A | For one fully specified semantic execution context, repeated construction yields byte-identical canonical manifest bytes and the same digest. | DERIVABLE at invariant level |
| T1-B | The manifest digest is computed over the exact canonical byte sequence exposed by the manifest contract; it is not independently reserialized by a consumer. | DERIVABLE at invariant level |
| T1-C | Changing a semantic field that the approved schema declares identity-bearing changes canonical bytes and digest. | DERIVABLE once the approved field list is available |
| T1-D | If any required execution-context field is `UNAVAILABLE`, dispatch is blocked; no guessed/default/empty substitution makes it dispatchable. | DERIVABLE from owner selection |
| T1-E | Multiple `UNAVAILABLE` fields still block dispatch; the gate is not weakened by the number or ordering of unavailable values. | DERIVABLE from owner selection |
| T1-F | Public manifest representation exposes identity metadata/digests but not source or input contents. | DERIVABLE and preserves existing privacy invariant |
| T1-G | Canonical bytes carry an unambiguous schema/canonicalization identity according to the approved packet. | Direction selected; exact encoding remains packet-dependent |
| T1-H | Independent implementations given the same approved semantic context produce the same bytes and digest. | Contract assertion; cross-language implementation evidence is NOT RUN |
| T1-I | Missing required data is fail-closed. Missing and explicit `UNAVAILABLE` remain distinct unless the approved schema explicitly defines otherwise. | Safe derivation; exact distinction needs schema text |

### Not yet safe to instantiate as golden vectors

The exact Claude-approved D-INT-01B draft was not present in the files retrieved for this pass. Therefore this report does **not** invent:
- the complete semantic field list or exact field names;
- field ordering, canonical serialization/encoding, escaping or normalization;
- logical-name grammar, duplicate/case/Unicode handling or collection-order policy;
- missing-versus-`UNAVAILABLE` equivalence;
- empty source/input semantics; or
- literal canonical-byte golden vectors and expected digest constants.

Those details must be transcribed from the approved draft before byte-level fixtures can be authored. This is a bounded evidence dependency, not a reason to discard the derivable abstract invariants above.

## 4. Dispatch seam and test boundary

The current `build_request_manifest` path builds a manifest; it does not itself expose an existing coordinator dispatch seam that enforces the new `UNAVAILABLE` gate. T1-D/T1-E are therefore contract/model assertions at the manifest-to-dispatch eligibility boundary, not claims about current implementation behavior. A future test derivation must name that seam explicitly rather than pretending the builder already blocks dispatch.

No test was added, edited or run. No CI was started. No production implementation, migration, host/provider/runtime decision or external workload was performed.

## 5. Relationship to later authorized units

D-INT-02A, D-INT-03A, D-INT-04 4A/4B and D-INT-05B are recorded for sequencing. This T1 pass does not derive T2–T7 or the T9 extension. D-INT-04 4C remains deferred; T8 remains unauthorized/out of scope. Report format 1 remains historical baseline; incompatible future changes use format 2, but no format migration is implemented here.

## 6. Disposition

- **T1:** MODEL-ONLY DERIVATION RECORDED; abstract assertions are available; byte-level golden vectors remain BLOCKED pending exact approved D-INT-01B packet text.
- **Tests / CI:** NOT RUN.
- **Source / tests:** UNCHANGED.
- **Issue #1:** OPEN; seven acceptance criteria remain unchecked.
- **WP-09:** BLOCKED.
- **PR #2/#3/#4:** untouched.
- **Pyodios historical artifact:** preserved; never rerun.
- **Budget / external actions:** $0; no spend, provider workload, deployment, account creation or external submission.

**Next authorized unit:** T2 model-only derivation, after preserving the same source/test pins and separating abstract identity invariants from any missing exact packet detail. U244 remains paused backlog; it is not marked done or removed.
