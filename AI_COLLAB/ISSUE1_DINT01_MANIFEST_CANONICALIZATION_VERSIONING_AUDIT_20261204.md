# Issue #1 — D-INT-01 manifest canonicalization and versioning source audit

**Date:** 2026-12-04  
**Status:** Source-only audit at exact branch HEAD; owner decision remains OPEN; NOT IMPLEMENTED / NOT RUN.  
**Audited HEAD:** `2fc66acc8256748273005af0f4eef9af80af0394`  
**Scope:** Manifest input validation, serialization/digest construction, ordering, naming, empty inputs, receipt digest inclusion and T1/T2/T6 dependencies.

## 1. Exact source baseline

| File | Blob at audited HEAD |
|---|---|
| `scripts/request_manifest.py` | `d48941370cfce9d746fa74f0c41dde2b6d349e9b` |
| `scripts/test_request_manifest.py` | `e58becceed4445ae8ab973346a58f4829f7e8daa` |
| `scripts/result_receipts.py` | `fb35c47e5b423f2b56b6631095b24a595b0a8a18` |
| `scripts/test_request_manifest_receipt.py` | `e89733c21c4ed0214d26b3b7e25c2b31e50a71b7` |
| `scripts/test_result_receipts.py` | `5ddf77b52c3e8419c13e99210a327e0a87d3405e` |

Compared against D-INT-01 in `ISSUE1_INTEROPERABILITY_CONTRACT_DECISION_REGISTER_20261204.md`, T1/T2/T6 in `ISSUE1_DETERMINISTIC_INTEROPERABILITY_TEST_SPEC_20261204.md`, the interoperability contract §3–4, and the decision/evidence traceability matrix. All are proposals or source/test inventories; none supplies an owner-selected canonical schema.

## 2. Manifest construction actually implemented

### 2.1 Fields and digest chain

`RequestManifest` is a frozen dataclass with source byte length, source SHA-256, an ordered tuple of `InputRecord` values, input-manifest SHA-256 and aggregate manifest SHA-256. Each input record contains only logical name, byte length and content SHA-256. `public_view()` exposes those values and no source/input bytes.

The builder converts accepted source and input `bytearray` values to immutable `bytes`, hashes raw bytes with SHA-256 and records byte lengths. It serializes the ordered list of each record's `__dict__` using compact JSON separators and `ensure_ascii=True`, encodes that text as ASCII, and hashes it as `input_manifest_sha256`. It then serializes a body containing source length, source digest and input-manifest digest with `sort_keys=True`, compact separators and ASCII encoding; SHA-256 of those bytes is `manifest_sha256`.

Consequences:
- Input order is semantically significant because the input records are serialized as an array without sorting.
- Source contents and input contents are represented through length/digest, not retained in the manifest.
- The aggregate digest commits to the input-record serialization indirectly through its digest, and directly to source length/digest.
- No canonical serialized bytes, encoding identifier, schema version or canonicalization version are exposed as a first-class field.
- The JSON settings currently rely partly on Python defaults (notably `ensure_ascii=True` for the aggregate body and default JSON behavior beyond explicitly supplied separators/sort order). This describes current Python behavior; it is not a cross-language canonical JSON specification.

### 2.2 Input and name validation

Source and input content accept `bytes` or `bytearray`; a `str` is rejected with `ManifestRejected`. Empty source bytes and empty input content are accepted. The default input collection is an empty tuple.

Each iterated input pair is unpacked into `name, content`. Names must be strings, non-empty, contain neither slash nor backslash, and have no leading/trailing whitespace (`name.strip() == name`). There is no explicit normalization, case folding, Unicode normalization, filename-character allowlist, length bound or duplicate-name rejection. Names such as `.` and `..` are not rejected by this builder's current checks; they contain no separator and are non-empty. Interior whitespace and Unicode are also not categorically excluded. These observations are not a recommendation to accept or reject them; the owner decision has not selected the logical-name grammar.

The `inputs` parameter has a tuple annotation but no explicit runtime container/type validation. Iteration and pair-unpacking therefore define behavior for non-tuple iterables and malformed entries; failures may arise from Python iteration/unpacking rather than the documented `ManifestRejected` path. The five focused tests do not characterize those malformed-container cases.

## 3. Existing focused tests and uncovered boundaries

The current `test_request_manifest.py` contains five tests:
- same source/input bytes yield the same aggregate digest, and public view does not expose source text;
- changed source bytes change source and aggregate digests;
- changed input bytes change input-manifest digest while source digest remains the same;
- reversing two inputs changes aggregate digest;
- a nested slash-containing name is rejected.

These tests establish deterministic behavior for those examples. They do not establish cross-language canonical bytes, golden serialized vectors, a versioned schema, duplicate-name semantics, case/Unicode normalization, `.`/`..` policy, empty-source policy, a complete allowed-name grammar, or malformed collection/pair rejection. They also do not assert exact bytes used for either digest; serialization is currently internal to the builder.

## 4. Receipt digest binding actually implemented

`ResultReceipt.request_manifest_sha256` is optional. In `create_receipt()`, omission leaves the field `None` and omits the key entirely from the canonical receipt object before hashing. When supplied, the value must be a lowercase 64-character hexadecimal SHA-256 string and is included in the canonical object, so it contributes to `receipt_sha256`. The resulting receipt exposes the optional digest. Source text is not stored.

The focused `test_request_manifest_receipt.py` has four tests:
- omitted digest preserves the old receipt shape/hash across equivalent fresh stores;
- a digest produced by `build_request_manifest` appears in the receipt, changes the receipt hash versus omission, and does not expose source text;
- changing source bytes and binding each resulting digest produces different receipt hashes in separate stores;
- malformed digest text is rejected.

This confirms optional digest inclusion and legacy omission compatibility. It does **not** establish reservation binding: `create_receipt()` accepts a caller-supplied digest string and does not look up a previously reserved manifest for the effect/attempt. No manifest registry or reservation record is consulted in this method. The source also does not require all receipts for one attempt to include the same digest; whether omission or a changed digest on a later same-attempt receipt is permitted is therefore not decided by this seam.

The focused changed-source test uses separate stores, so it proves digest-to-receipt-hash influence, not same-revision-key conflict behavior specifically for a changed manifest digest. Source logic does include the optional digest in the receipt fingerprint; a changed fingerprint under an already-used revision key follows the general immutable-revision conflict path. That is a source-level inference, not a separately named manifest-specific test.

## 5. Concrete gaps versus owner decisions

**VERIFIED from source/test definitions**
- Source bytes and ordered input records contribute to the manifest digest chain.
- Input order changes the digest.
- Byte lengths and SHA-256 values are represented; source/input bytes are not retained.
- Basic unsafe path-separator names and string content are rejected.
- Receipt digest inclusion is optional, validated as lowercase SHA-256 when supplied, and changes the receipt fingerprint.
- Omitting the receipt digest preserves the legacy receipt fingerprint shape.

**Not established**
1. **Canonicalization/version identity:** no schema or canonicalization version field, version transition rule, public canonical bytes or language-independent byte contract.
2. **Semantic completeness:** no entrypoint, runtime, effective resource/policy revision, or explicit unavailable markers; no command/effect/attempt identity in the manifest itself.
3. **Name/collection edge semantics:** duplicate names, case collisions, Unicode normalization, dot segments, control characters, maximum name length, empty source/input policy and malformed iterable/pair behavior are unselected or untested.
4. **Reservation-to-receipt lineage:** optional receipt digest is caller-supplied, not verified against an immutable manifest reserved to the named effect/attempt.
5. **Compatibility/migration:** no versioned legacy interpretation or migration fixture. Tightening the optional digest to mandatory would change existing receipt behavior and is not authorized.

## 6. Safe disposition and test dependencies

Do not create canonical-byte golden vectors or normalize names in this unit: doing so would silently select the exact D-INT-01 policy the owner has not chosen. Preserve the existing five manifest tests and optional receipt compatibility tests.

- **T1 remains BLOCKED** pending owner choices for schema/canonicalization version, semantic fields, byte encoding/serialization, ordering, name normalization/case/duplicates, empty-input rules and migration.
- **T2 remains BLOCKED** pending D-INT-02 reservation authority and a stable manifest identity contract.
- **T6 remains BLOCKED** pending whether manifest binding is required and how the reserved digest becomes authoritative for the receipt. Do not silently remove legacy omission compatibility.
- T3/T4 changed-request and correction assertions that depend on stable manifest semantics remain blocked by D-INT-01 plus D-INT-02.
- Existing LOOP/CASE/OD identifiers and report format 1 remain unchanged. This audit does not alter the semantic request contract or make acceptance claims.

No code, tests, workflows, schemas, canonical IDs, owner decisions, receipt compatibility or runtime/provider/host/storage/transport choices changed. Tests, CI, device and host execution were **NOT RUN**. Issue #1 remains OPEN; C0 remains BLOCKED / INCOMPLETE. Preserve the Pyodios artifact/no-rerun rule and owner-controlled PR #2/#3/#4.
