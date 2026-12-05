# START HERE (AI chats): PocketCode
Updated 2026-12-05; Units 21–57 DONE. Unit 58 next.

## Rules
0. This file is active queue authority. Retry fresh GitHub reads; old blockers are not evidence.
1. Use the GitHub connector tools. Never use a coding-workspace or Codex handoff.
2. One unit per continue; max 6 commits, 3 files/~400 lines and 25 calls. Read dependencies. Docs/tests only unless specified.
3. No preliminary checkpoint. Finish work, then final commit updates CHECKPOINT and this file (DONE + run ID/SHA). Next continue starts the next TODO.
4. Never claim CI passed without a run id. Tags: VERIFIED / INFERRED / UNKNOWN / NOT RUN.
5. Not handing off is not failure. Never use a coding workspace; empty sources/ and .codex/.chatgpt-projects are not this repo. Use GitHub. Retry failed writes once, then Contents API and verify branch. Missing-file 404 is not a stop. Never message another chat.
6. No threading, locks or re-entrancy. Do not modify draft PRs #2, #3 or #4. Never rewrite a file over 1,500 words. This repo is public: no private data.
7. Finish before replying; up to 40 lines after commit.
8. Finish the first unfinished unit, including uncommitted DOING. Never message another chat or tell one to stop.

## APPROVED QUEUE (do the first unit not marked DONE). An empty list does not mean the project is finished. Never reply that the queue is empty, and never stop. If every line is DONE, do the first BACKLOG item in this same reply.
1. [DONE] Grant-model tests: envelope identity, transition replay/order and outbox idempotence, event preservation and unknown-identity rejection. Exact-head Actions run 47030621343 passed 284 tests at 018be71.
2. [DONE — Issue #5 closed] Exact-head run 47030621343 (#82) verified SHA 018be711580cbdaafd7d340a8b020fa86288014e, Python 3.12.16, 284/284 tests; both jobs passed and mirror skipped. Later docs-only commits are not covered.

## BACKLOG (the project continues here when the list above is all DONE)
1. [DONE] Pyodide/WASM vs embedded CPython desk comparison against the frozen first-run matrix; both NOT RUN and not Issue #1 live acceptance. No runtime/vendor selection or live action.
2. [DONE — Issue #5 closed] Exact-head CI failure mirror verified; see approved queue item 2 and `AI_COLLAB/STATE.md`.
3. [DONE] Owner-run packet prepared: Pyodios oracle-matching artifact exists but Editor PythonError made the full run INCONCLUSIVE; preserve/no rerun. Native CPython and PocketCode host remain unestablished; preparation is not authorization.
4. [DONE] Acceptance crosswalk separates substrate, competitor and actual-host proof; no live action or runtime selection.
5. [DONE] BOOT/startup contract aligned: fresh GitHub reads, live HEAD/commit recovery, one unit per continue, no preliminary checkpoint, final continuity commit, no handoff.
6. [DONE — finite error fixtures] Added/indexed `ISSUE1_FINITE_ERROR_FIXTURE_EXTENSION_20261204.md`: separate SyntaxError and ValueError fixtures, evidence rules and fresh-workspace boundaries. Canonical CSV unchanged. NOT RUN; not authorization.
7. [DONE — integrated finite-suite matrix] Added/indexed `ISSUE1_INTEGRATED_FINITE_SUITE_MATRIX_20261204.md`: four cases, separate workspaces and evidence axes. Preserve Pyodios workspace; any new success attempt needs a fresh project and explicit authorization. NOT RUN.
8. [DONE — host/security desk] No PocketCode runner found; C0–C5, decision packet and security matrix indexed. Live security NOT RUN/UNKNOWN; no candidate selected.
9. [DONE — $0 eligibility gate] Indexed candidate-neutral identity/cost/account/execution/capability/scope criteria; no candidate eligible, no live action or selection (`98c5d97f`).

10. [DONE — C0 intake] Owner target/candidate/$0/proof inputs and action gates recorded (`94be5df9`); readiness is not authorization.

8. [DONE — request digest] `scripts/request_manifest.py` binds source/input/order into a digest, not source text; later receipt work adds optional digest binding. Model only; no host acceptance.

11. [DONE] Receipt optionally binds request-manifest digest; omission preserves legacy hash, changed source changes receipt hash; source text absent. Local tests: 66 existing + 4 new passed; not phone validation.

12. [DONE — report line only; Issue #1 stays OPEN] `format_report` prints `Request manifest:` as the 64-hex digest, `unknown`, or `invalid`. It never prints source text. Local report tests: 14 passed. Not a phone run.

11. [DONE — semantic provenance trace] Manifest binding gaps across attempts/corrections/reports mapped to LOOP/CASE; NOT IMPLEMENTED / NOT RUN (`f29ad7ac`).
12. [DONE — report-copy truthfulness] Exact report-byte binding and copy-versus-ack gaps documented; proposal only, NOT RUN (`658db9e`).
13. [DONE — retention/latency/provider limits] Storage lifetimes, unmeasured latency and UNKNOWN provider limits documented; criterion NOT SATISFIED (`0101266`).
14. [DONE — pricing/cost ledger] Dated app-store/hosting/sandbox/cache assumptions and per-run/monthly evidence formula documented; no rates refreshed or cost measured (`7bee698a`; index `7c399ff2`).
15. [DONE — mobile UI synthesis] Defer broad UI investment; prioritize provider-neutral receipt/interoperability; user demand UNKNOWN (`f2c0745b`).

16. [DONE] User-demand validation protocol; 6–8 exploratory sessions and evidence/$0 gates; NOT AUTHORIZED / NOT RUN.

17. [DONE] Interoperability contract `ISSUE1_TASK_ATTEMPT_RECEIPT_INTEROPERABILITY_CONTRACT_20261204.md` (1,467 words); identity, manifest, attempt, receipt and publication proposal; NOT IMPLEMENTED / NOT RUN.

18. [DONE] Conformance inventory `ISSUE1_INTEROPERABILITY_CONFORMANCE_GAP_TEST_INVENTORY_20261204.md` (1,126 words); existing/missing tests and host-only proof; NOT RUN.

19. [DONE] Deterministic test spec `ISSUE1_DETERMINISTIC_INTEROPERABILITY_TEST_SPEC_20261204.md` (1,087 words); prerequisites and T1–T9; NOT RUN.

20. [DONE] Decision register `ISSUE1_INTEROPERABILITY_CONTRACT_DECISION_REGISTER_20261204.md`; five OPEN decisions and T1–T9 dependencies.

21. [DONE] Decision/evidence matrix `ISSUE1_INTEROPERABILITY_DECISION_EVIDENCE_TRACEABILITY_20261204.md`; maps D-INT-01..05 to source, tests, T1–T9 and LOOP/CASE/OD.

22. [DONE] Owner response packet: five D-INT decisions, A/B/C choices and authorization limits; no decisions inferred.

23. [DONE] Owner packet audit clarified T1–T9 prerequisites, T8 baseline/golden and T9 duplicate guard; NOT RUN.

24. [DONE] Added T8 format-1 source baseline; exact bytes not captured and golden assertions BLOCKED (`d2628eaa`; INDEX `f9ebbc4f`).
25. [DONE] D-INT-04 audit `ISSUE1_DINT04_PUBLICATION_RECEIPT_SOURCE_AUDIT_20261204.md` (`e306c0f`): immutable receipt ID, destination/key and outcome/time fingerprint; no exact report-byte binding, host copy proof or recipient acknowledgement. T7 BLOCKED; NOT RUN.
26. [DONE] D-INT-05 audit mapped artifact/receipt/quarantine/grant tests; authenticated producer provenance, read-back and receiver proof remain absent. T9 provenance/adapter proof BLOCKED; NOT RUN (`7788fe30`; INDEX `58a05c00`).

27. [DONE] D-INT-03 currentness/history audit: per-attempt stale fences exist; global current/history policy absent; T5/cross-attempt T9 BLOCKED.
28. [DONE] D-INT-01 manifest audit: source/input digest exists; schema/version/full semantic identity and reservation binding unresolved; T1/T2/T6 BLOCKED.
29. [DONE] D-INT-02 attempt audit: caller-supplied IDs, no coordinator authorization seam, same-attempt retry, no correction parent; T2/T3/T4/T6 BLOCKED.
30. [DONE] Units 26–29 delta audit: coordinator manifest/auth gaps and T9 duplicate guards; owner packet source facts reconciled.
31. [DONE] Owner packet records coordinator authorization, receiver AttemptId and receipt-digest forwarding gaps; choices unchanged.
32. [DONE] Coordinator/receiver coverage audit: lower-level auth, idempotency and digest tests exist; composition gaps remain. NOT RUN.

33. [DONE] Reconciled T2/T3/T4/T6 inventory coverage; gates unchanged.
34. [DONE] Reconciled decision/evidence matrix T2/T3/T4/T6 coverage; gates unchanged.
35. [DONE] Added exact test names and coordinator composition gaps to owner packet; choices/gates preserved (`d5cac638`).

36. [DONE] Audited five prompts/grouping; canonical D-INT IDs and attempt-authority/currentness separation preserved all options (`4c26c070`).
37. [DONE] Matrix dependency audit separated D-INT-02/T2 lineage prerequisites from D-INT-03 currentness (T5/cross-attempt T9 only); T8/T9 boundaries preserved. Matrix 1,429 words; NOT RUN (`14cc8b1b`).
38. [DONE] Verified all 124 INDEX paths against the complete 345-blob branch tree; zero missing. Refreshed matrix/owner-packet descriptions; queued matrix label cleanup.
39. [DONE] Normalized all seven abbreviated D-01..D-05 references in the decision/evidence matrix to D-INT-01..05 after checking each mapping. Labels only; dependencies, semantics, OPEN/BLOCKED states and owner choices unchanged. Matrix 1,429 words; commit `17e54af1`; NOT RUN.
40. [DONE] Cross-audited D-INT scope, dependencies and OPEN/BLOCKED status across register, contract, T1–T9 spec, owner packet and matrix. Corrected register-only T5/T6 sequencing, T4/T6 lineage attribution, D-INT-05 provenance scope and T8 baseline/golden distinction. No gate/owner choice changed; register 1,442 words; NOT RUN (commit `6a4a7b93`).
41. [DONE] Audited T1–T9 inventory status/coverage against register, spec and matrix. T5=D-INT-03; T6=D-INT-01/02+T2; T4/T6 not D-INT-03. T8 baseline independent/not captured, golden acceptance D-INT-04 blocked. T9 integrity retained; currentness D-INT-03 and provenance D-INT-05 remain gated. Inventory 1,438 words; NOT RUN (`54b226e3`).
42. [DONE] Owner packet T4/T5/T6/T8/T9 gates reconciled; choices unchanged.
43. [DONE] Contract T1–T9 gates/dependencies reconciled.
44. [DONE] Verified 13 contract source paths/blob pins.
45. [DONE] T1–T9 source/test crosswalk; host gaps preserved.
46. [DONE] Matrix active source/test paths and gates audited.
47. [DONE] Owner packet source/prompt audit; gates unchanged.

48. [DONE] Event producer identity is not artifact-byte provenance; T9 D-INT-05 gate.
49. [DONE] Grant replay ordering and receipt-head/digest delta reconciled; owner policy unchanged.
50. [DONE] T9 overlap retained model integrity/release coverage; producer-to-bytes link absent; NOT RUN.
51. [DONE] Exact T9 method evidence reconciled in matrix/packet; gates unchanged.
52. [DONE] D-INT-04 manifest-line source/test delta reconciled across matrix, packet, inventory and T8 baseline; exact bytes NOT CAPTURED, T7/T8 golden gates unchanged; audit indexed (baseline b8198e370e1ce0bd55e27e3b0ff7bea17cbcde1f).
53. [DONE] Manifest→receipt→report trace: coordinator omits optional digest; formatter accepts mapping, not receipt; tests are helper-only. No end-to-end path (Unit 53 audit; NOT RUN).
54. [DONE] Publication audit: only store definition + test callers; attempt idempotency exists, payload bytes/revision and receiver acknowledgement do not. T7 BLOCKED; NOT RUN (`661e058e`).
55. [DONE] Reconciled Unit 54 findings across D-INT-04 owner packet, matrix and T7/T8 inventory; gates preserved (`83c2d1ec`). NOT RUN.
56. [DONE] Cross-checked D-INT-04 contract/register against packet, matrix, inventory and T8 baseline; clarified proposal wording only. D-INT-04 OPEN; T7 BLOCKED; T8 exact bytes NOT CAPTURED/golden BLOCKED. NOT RUN.
57. [DONE] Revalidated T8 historical pins: all three exact at baseline commit `1b0e8fa`; formatter/test drift introduced by `06497fc`, spec crosswalk drift by `7273c6a`. Historical baseline remains a snapshot, not current-branch compatibility proof. No execution/golden capture/gate change; NOT RUN.
58. [TODO] Source-only review T8 baseline and active inventory/decision docs for claims conflating historical format-1 snapshot with current output or normative compatibility approval. Record exact stale/misaligned claims only; preserve historical pins and owner gates.
