# PocketCode checkpoint

Repo: marcelosofficial-ctrl/PocketCode-
Branch: pocketcode-ai-workflow-director-research-2026-10-28
Updated: 2026-12-13 after U242.

U241 audit report: AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_BATTERY_STATUS_API_AUDIT_20261212.md; report commit `6569d2d5d2da924e683679dd90c3c80751cbe5a5`. Reviewed starting HEAD: `30572c86353e1bc0f9802493eac0c28e804e4b1a` (the verified U240 final branch head). Exact source pins: checker `c001976cca4e243d762e4fc3274d3f0cc6556890`; tests `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6`; preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`.

No Battery-specific checker guard, focused test fixture, preview API use or explicit Battery policy in SECURITY.md. The checker scans inline script blocks against a finite forbidden-pattern tuple; canonical `navigator.getBattery()` is not matched by a Battery-specific pattern. W3C identifies fingerprinting/privacy risk and the `battery` Permissions Policy feature; unavailable values can be represented by synthetic full/charging defaults. MDN marks the API limited availability and secure-context-only; Mozilla Bug 1313580 records Firefox 52 web-content removal. M241-01 is a bounded owner-gated proposal only.

No source/test/preview/SECURITY edits or runs; no battery reads, device/browser action, telemetry, network, provider, host, deployment, spend, PR or Issue #1 action. Issue #1 remains OPEN with seven unchecked criteria; WP-09 remains BLOCKED. Tests, CI, browser/device/runtime/provider/host validation NOT RUN.

U241 continuity commits before this checkpoint: START_HERE `50fcf42aaaa25305326f308a2dd7172c5c013dc8`; STATE `94e156fc6f7b358206c5097c5729a435b633f674`; NEXT_TASK `9ef9a1001b0d098ca9d51ca65c4b07b53b5ae22b`; INDEX `e650ac5364ab2b60bcf816473487520b052f087e`. This checkpoint is the sixth U241 commit; re-fetch the branch ref after this write for its final SHA.

U242 audit report: AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_IDLE_DETECTION_API_AUDIT_20261212.md; report commit `c4b134c5102041167a15abd95bdd54e39f0398ac`. Report source pins: checker `c001976cca4e243d762e4fc3274d3f0cc6556890`; tests `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6`; preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. No dedicated Idle Detection checker guard, focused fixture, preview use or explicit SECURITY policy found. M242-01 remains owner-gated. No source/test/preview/SECURITY changes; checker, tests, CI, browser/device/runtime NOT RUN. Issue #1 OPEN with seven unchecked criteria; WP-09 BLOCKED; PR #2/#3/#4 untouched. NEXT_TASK records report and continuity sequence.

U242: [DONE] source-pinned audit report and all five continuity records committed. U242 was documentation-only; no implementation or owner-gated validation performed.

Next: U243 — refresh live queue and inspect the next distinct unreviewed boundary.


U243 Web MIDI API audit: `AI_COLLAB/CHATGPT_G2_MOBILE_PREVIEW_WEB_MIDI_API_AUDIT_20261213.md`; report commit `683d1ba5a2077f1f7175f1b72857cf0b1fbcd34e`. Reviewed starting HEAD `c06531732444df8ca10a64293b322e76ad409cca`. Exact pins: checker `c001976cca4e243d762e4fc3274d3f0cc6556890`; tests `47e0d4df42071217d2bdf64c82f5a50e2ec0dfa6`; preview `ea4715d92c53825e835a54dda21828206e8f2946`; SECURITY `e4009c48bd474b1106e253ea25f1f2fb769f3d7a`. No MIDI-specific guard, fixture, preview use or explicit policy. M243-01 owner-gated. Upstream standards/browser support NOT RESEARCHED; checker, tests, CI, browser/device/runtime NOT RUN. Issue #1 remains OPEN with seven unchecked criteria; WP-09 BLOCKED; PR #2/#3/#4 untouched. U243 is documentation-only. Next: U244.


## Owner authorization and T1 model-only derivation — 2026-12-13

Owner selections: D-INT-01 B (execution-context manifest with canonical bytes; any UNAVAILABLE field blocks dispatch); D-INT-02 A (authorized rerun is a new attempt under same command/effect, typed authorization and coordinator-allocated identities; redelivery is not rerun); D-INT-03 A (newest authorized attempt current; failure does not restore older; unknown ordering = UNKNOWN); D-INT-04 4A A (format 1 historical baseline), 4B B (format 2 for incompatible changes), 4C DEFER (acknowledgement out of scope); D-INT-05 B (coordinator-measured, not authenticated; producer UNKNOWN; read-back and quarantine required).

Owner authorized model-only derivation for T1–T7 and T9 extension, one unit per pass; no test edits or execution. T1 report: `AI_COLLAB/CHATGPT_ISSUE1_T1_MODEL_ONLY_DERIVATION_20261213.md`. T1 abstract invariants are recorded. The exact approved Claude D-INT-01B packet was not recovered, so concrete field list, encoding/order/normalization and golden-byte vectors remain unasserted. T2 next. T8 unauthorized; 4C deferred. U244 paused backlog. Issue #1 OPEN (seven unchecked criteria); WP-09 BLOCKED; PR #2/#3/#4 untouched. Tests/CI NOT RUN; source/tests unchanged; no production work, migration, deployment, provider workload or spend.


## T2 model-only derivation — 2026-12-14

Report: `AI_COLLAB/CHATGPT_ISSUE1_T2_MODEL_ONLY_DERIVATION_20261214.md`; report commit `a5ad9bd245e3c1f8b2d9f70fbcfe679195186e42`. Reviewed exact T1 source pins: `scripts/request_manifest.py` blob `134546e1927d8e3c356f29ccc7351f81a9872cc4`; `scripts/test_request_manifest.py` blob `e58becceed4445ae8ab973346a58f4829f7e8daa`.

D-INT-02A model-only assertions: stable command/effect identities across an authorized rerun; fresh coordinator-allocated attempt identity; typed authorization scoped to command/effect and new attempt; transport redelivery does not create an attempt; duplicate authorization replay cannot multiply attempts; stale/missing/mismatched authorization fails closed; prior attempts remain separately attributable. Nine abstract scenarios recorded. Exact identifier grammar, authorization schema, single-use/idempotency representation, atomicity/storage/concurrency/recovery and wire bytes remain unspecified pending approved packet. No production coordinator claim.

No source/test edits or test execution; CI NOT RUN. Issue #1 OPEN with seven unchecked criteria; T8 unauthorized; U244 remains paused. T3 is next authorized model-only unit. START_HERE update commit: `0969d6966233d901e9a108e8ecc117b8f834351a`.


## 2026-12-21 — T3 model-only derivation complete

Report: `AI_COLLAB/CHATGPT_ISSUE1_T3_MODEL_ONLY_DERIVATION_20261221.md`. T3-A..T3-J record the abstract distinction between transport redelivery/same-attempt retry and explicitly authorized rerun/new attempt, plus reconciliation adoption/retry and fail-closed boundaries. Source pins: request_manifest.py `134546e1927d8e3c356f29ccc7351f81a9872cc4`; test_request_manifest.py `e58becceed4445ae8ab973346a58f4829f7e8daa`; dispatch_reconciliation.py `165d141bc6ab47ad9d19d1ba537ab0e3e39aa16d`; test_dispatch_reconciliation.py `7bcfa95c5a077b3a5d31825f0db73f593ac4d6a9`; fake_outbox.py `bc31c2c241ce898374cbb145963e9fd12150c194`; test_fake_outbox.py `a99bf56978931af92f8823b6301cdd1ca195cf00`; fake_coordinator.py `6d1b82b911a46963d571f1b78d5e64eaa816df72`; test_fake_coordinator.py `bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271`. Exact D-INT-01B semantic/canonical bytes and concrete D-INT-02 authorization/atomicity/recovery remain unresolved. No source/test edits; tests and CI NOT RUN. **Next: T4 model-only derivation.** Issue #1 remains OPEN; T8 unauthorized; 4C deferred; U244 paused.


## 2026-12-21 — T4 model-only derivation complete

Report: `AI_COLLAB/CHATGPT_ISSUE1_T4_MODEL_ONLY_DERIVATION_20261221.md`. T4-A..T4-K derive explicit correction-parent lineage at command/effect/attempt level, immutable predecessor A evidence/receipts/artifacts, B-scoped evidence, rejection of cross-attempt receipt predecessor/artifact reuse, and identical-byte authorized rerun distinction. Reviewed pins: fake_outbox.py `bc31c2c241ce898374cbb145963e9fd12150c194`; test_fake_outbox.py `a99bf56978931af92f8823b6301cdd1ca195cf00`; fake_coordinator.py `6d1b82b911a46963d571f1b78d5e64eaa816df72`; test_fake_coordinator.py `bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271`; event_journal.py `e64d18be2821a595fa417c1d61a15e6d7674cb8b`; test_event_journal.py `d30d95e2b9ea0e994f286903777f9bde17d07300`; result_receipts.py `fb35c47e5b423f2b56b6631095b24a595b0a8a18`; test_result_receipts.py `5ddf77b52c3e8419c13e99210a327e0a87d3405e`. Current fake outbox uses a boolean new-attempt authorization and has no explicit correction-parent field; receipt predecessor is constrained to same effect/attempt; artifacts are effect/attempt bound. D-INT-01B semantic bytes, typed D-INT-02 authorization and durable lineage remain unresolved. No source/test edits; tests/CI NOT RUN. **Next: T5 model-only derivation.** Issue #1 OPEN; T8 unauthorized; 4C deferred; U244 paused.
