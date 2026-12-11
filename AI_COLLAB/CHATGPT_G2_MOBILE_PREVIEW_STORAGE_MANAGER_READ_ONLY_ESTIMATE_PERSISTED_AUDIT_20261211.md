# Unit 229 — StorageManager read-only estimate and persistence-state audit

**Date:** 2026-12-11  
**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`  
**Reviewed starting HEAD:** `6a6db93b111137527ec4a192d0935bd51b6719ba`  
**Disposition:** source-pinned static checker/test/preview inventory and standards review only.

## Scope and separation

This unit examines direct inline-script calls to:
- `navigator.storage.estimate()`, which returns estimated storage usage and quota for the current origin;
- `navigator.storage.persisted()`, which reports whether the origin's default storage bucket is already persistent.

Both are read-only observations. This is intentionally separate from U203's `StorageManager.persist()` request, which asks the user agent to change the bucket's persistence treatment. It is also distinct from U177's CacheStorage/OPFS access and other storage read/write surfaces. This unit does not audit `getDirectory()`, storage writes, `persist()`, aliases, computed properties, indirect invocation, worker-only access, or browser/device behavior.

The acceptance question is narrow: does the current mobile-preview checker explicitly reject these read-only storage-metadata queries, are there focused mutation fixtures, and does the current preview use them?

## Exact source pins

The active branch was fetched at starting HEAD `6a6db93b111137527ec4a192d0935bd51b6719ba`. Its latest five commits were:

1. `6a6db93b111137527ec4a192d0935bd51b6719ba` — correct U228 checkpoint line breaks.
2. `5aa91a30244e0b6d24d953e392634bfe71d11194` — U228 INDEX update.
3. `88e49ab50355547052cfd6ecaea9671e97dbfe65` — U228 CHECKPOINT update.
4. `75c197cb80973aa91347aea3e09d6110283be9e2` — U228 STATE update.
5. `71fc1105aa517b6c622761dc0863e01fe001934f` — U228 NEXT_TASK update.

| File | Blob SHA | Inspection |
|---|---|---|
| `scripts/check_mobile_prototype.py` | `c001976cca4e243d762e4fc3274d3f0cc6556890` | 812 lines; `FORBIDDEN_SCRIPT` and inline-script application |
| `scripts/test_check_mobile_prototype.py` | `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6` | 1,431 lines; 252 statically counted `test_*` methods |
| `prototypes/mobile-runner/index.html` | `ea4715d92c53825e835a54dda21828206e8f2946` | 224 lines |
| `SECURITY.md` | `e4009c48bd474b1106e253ea25f1f2fb769f3d7a` | 36 lines |

## Verified repository observations

1. The checker extracts inline `<script>` blocks and applies the fixed `FORBIDDEN_SCRIPT` tuple to their combined text. The tuple covers selected network, persistence, worker, dynamic-code, clipboard-read, file-read and DOM-injection surfaces. It contains no `StorageManager`, `navigator.storage`, `storage.estimate()`, or `storage.persisted()` predicate.
2. The focused test module has 252 statically counted test methods. It contains no `StorageManager`, `navigator.storage`, `storage.estimate()`, or `storage.persisted()` test fixture. Its sole `persistInventory` occurrence (line 994) is a local helper name in a file-inventory mutation, not a browser Storage API reference.
3. The pinned preview HTML contains no `StorageManager`, `navigator.storage`, `estimate()`, or `persisted()` reference. Its declared draft behavior remains session-only; this audit found no storage-metadata query in the page.
4. `SECURITY.md` contains general future execution-service isolation, quota and cleanup requirements, but no explicit mobile-preview policy for reading origin storage estimates or persistence state.
5. The checker rule is applied to inline scripts, so these observations do not establish coverage for external scripts, workers, aliases, computed access or deployed browser contexts. The present preview separately disallows external script loading.

**VERIFIED:** the pinned checker has no dedicated direct-call predicate for either read-only method; the focused tests have no corresponding fixture; the current preview does not call either method; and the security policy does not expressly address these metadata reads.

**INFERRED:** a direct inline-script mutation such as `navigator.storage.estimate().then(...)` or `navigator.storage.persisted().then(...)` is not rejected by a method-specific checker rule. This is a static coverage inference, not proof that every such mutation passes all other checker assertions.

## Security and privacy significance

The Storage Standard defines `estimate()` as an estimate of usage and quota, not an exact measurement. It explicitly notes that revealing storage availability can contribute to fingerprinting or disclose information beyond the origin. MDN likewise describes approximate usage/quota values and the `persisted()` boolean state. These calls do not themselves write data, request persistent-storage permission, or create a stored artifact. They nevertheless expose browser/origin state that the preview currently has no product need to inspect.

The returned values are user-agent-dependent and intentionally imprecise; do not treat them as device free-space measurements, stable capacity limits, or evidence that any particular data exists. `persisted()` reports the current bucket's persistence state; it does not request a change. U203 remains the separate audit for the state-changing `persist()` request.

## M229-01 — bounded regression proposal (owner-gated)

If Slice 1 is intended to prohibit browser storage introspection, consider inert source-only mutation fixtures for:
- direct `navigator.storage.estimate()`;
- direct `navigator.storage.persisted()`;
- promise handling that consumes the returned estimate/boolean, without executing any browser API.

Keep positive controls for the unchanged preview, ordinary prose mentioning storage quota, and the unrelated local helper identifier `persistInventory`. Do not call the methods, inspect actual storage, write data, request persistence, or create a browser context. Keep any eventual predicate narrow and explicitly document that aliases, computed properties and indirect invocation remain separate grammar gaps.

**Owner gate:** M229-01 is a proposal only. This audit does not authorize checker/test edits or runs, browser automation, storage access, new persistence behavior, runtime/provider/host/storage/origin selection, account creation, spend, deployment or external submission.

## Evidence and limits

- **VERIFIED:** active branch and latest-five snapshot; exact source blob pins; checker predicate inventory; test-method count and helper-name near miss; absence of API use in preview; SECURITY policy scope.
- **INFERRED:** the listed direct method calls lack a method-specific checker rejection rule.
- **UNKNOWN:** deployed origin/context, browser support and actual values returned by any user agent, storage contents, persistence state, or any future product need for these queries.
- **NOT RUN:** checker, Python tests, CI, browser, storage API calls, device, runtime, provider or host validation.
- **UNCHANGED:** no checker, test, preview, SECURITY, runtime, provider, storage, transport, origin or host edits; no spend, account, workload, deployment or external action.
- Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED.

**Unit 229 result:** the read-only `StorageManager.estimate()` and `persisted()` surface is not explicitly guarded or fixture-tested, and the current preview does not use it. M229-01 remains owner-gated. Next: Unit 230 — refresh the live queue and select a distinct unreviewed boundary.

## Public technical references

- MDN, [StorageManager](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager) — API surface and method summaries.
- MDN, [StorageManager.estimate()](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager/estimate) — estimated origin usage/quota and imprecision.
- MDN, [StorageManager.persisted()](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager/persisted) — read-only persistence-state result.
- WHATWG, [Storage Standard](https://storage.spec.whatwg.org/) — normative API definitions and usage/quota privacy considerations.
