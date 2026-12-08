# G2 — request-manifest bytearray input snapshot audit

**Unit:** 163  
**Date:** 2026-12-08  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed HEAD:** `fcb7c0cbdfb176d5d742494c59f9bc47d1930cc5`  
**Disposition:** exact-head source/test inventory only. No source/test edits, test execution or implementation authorization.

## Scope and result

This pass continues the G2 public-helper inventory without duplicating M135–M162. The selected public helper is `build_request_manifest(source, inputs=())`. Its source explicitly accepts `bytes` and `bytearray` for both source and each input payload. It immediately converts accepted values with `bytes(...)`, then stores only lengths and SHA-256 digests in immutable `InputRecord` / `RequestManifest` values. The source and input payload bytes are not retained in the returned manifest.

This establishes a narrow existing contract: mutable bytearray inputs are accepted, snapshotted at call time, and represented by the same digest/length as equivalent bytes. Mutation of the caller's original bytearrays after return should not alter the already-built manifest. That behavior follows from the explicit conversion and value-only records; the focused tests do not directly pin it.

## Exact source/test pins

| File | Blob |
|---|---|
| `scripts/request_manifest.py` | `134546e1927d8e3c356f29ccc7351f81a9872cc4` |
| `scripts/test_request_manifest.py` | `e58becceed4445ae8ab973346a58f4829f7e8daa` |
| `scripts/test_report_fields.py` | `645ccc22d9f399bdba776dcbae68bc3079ddb8b7` |
| `scripts/test_request_manifest_receipt.py` | `e89733c21c4ed0214d26b3b7e25c2b31e50a71b7` |

## Source-grounded behavior

1. Source type check permits `bytes` or `bytearray`; unsupported source types raise `ManifestRejected("source must be bytes")`.
2. Source is copied/coerced to immutable `bytes` before length and digest calculation.
3. Each input record is unpacked from the supplied iterable; its logical name is checked using the existing single-segment rule. Input content accepts `bytes` or `bytearray`, otherwise the helper raises `ManifestRejected("input content must be bytes")`.
4. Each accepted input content value is converted to immutable `bytes` before length/digest calculation. The resulting frozen `InputRecord` stores only logical name, byte length and digest.
5. The returned frozen `RequestManifest` stores a tuple of those records and digest/length metadata. `public_view()` emits fresh metadata dictionaries, not source or input contents.

## Existing focused coverage and gap

- `test_request_manifest.py` covers deterministic byte inputs, changed source/input, order-sensitive input manifests and unsafe nested names. Its fixtures use `bytes`; no direct `bytearray` input appears.
- `test_report_fields.py` checks digest-only report fields and source exclusion using `bytes`.
- `test_request_manifest_receipt.py` checks receipt binding and compatibility using `bytes`.
- None of these focused files directly checks bytearray acceptance for both source and input payloads, equivalence with bytes, or isolation from post-construction caller mutation.

## M163-01 — proposed narrow test delta

**Classification:** settled current helper behavior; test proposal only, requires explicit G2 implementation authorization.

Add focused tests without changing production code or choosing new schema policy:

- `test_bytearray_source_matches_equivalent_bytes_manifest`: build from a bytearray source and from equivalent bytes; assert equal source length, source digest and manifest digest.
- `test_bytearray_input_matches_equivalent_bytes_manifest`: build with a bytearray input payload and equivalent bytes; assert equal input length/digest, input-manifest digest and overall manifest digest.
- `test_mutating_bytearray_inputs_after_build_does_not_change_manifest`: build from mutable source and input buffers, snapshot the public view/digest values, mutate both original buffers, then assert the manifest and its public view retain their original values. Include a bytes-based control.

Keep assertions to the current documented type acceptance, snapshot timing and deterministic digest behavior. Do not broaden into tuple/record shape, generator exhaustion, duplicate logical names, Unicode/case normalization, filename policy, schema versioning, serialization changes or new exception taxonomy; those remain unresolved and owner-gated.

## Evidence classification and limits

- **VERIFIED (source inspection):** branch HEAD and four blob pins above; helper performs explicit `bytes(...)` conversion before hashing and stores metadata only.
- **VERIFIED (test inspection):** the focused suites listed above do not contain direct bytearray cases.
- **INFERRED:** the three proposed tests exercise the uncovered, already-expressed bytearray contract.
- **NOT RUN:** all tests, CI, browser, runtime, provider, integration and device checks.
- **UNCHANGED:** no source/test files modified; no G2 implementation permission inferred. Issue #1 remains OPEN with seven unchecked acceptance criteria. WP-09 remains BLOCKED.

**Unit 163 result:** bounded bytearray snapshot gap identified and recorded. Next: Unit 164, continue the exact-head public-helper inventory without duplicating M135–M163.
