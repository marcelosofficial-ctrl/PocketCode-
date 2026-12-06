# START HERE (AI chats): PocketCode
Updated 2026-12-06; Units 21–75 done; next 76.

## Rules
0. Refresh the queue; stale blockers are not evidence.
1. GitHub only; no coding workspace/handoff or other-chat messages.
2. One unit per continue; max 6 commits/25 calls.
3. No preliminary checkpoint; finish with DONE, SHAs and next step.
4. CI claims need run IDs; label evidence VERIFIED/INFERRED/UNKNOWN/NOT RUN.
5. Ignore empty sources/ and .codex/.chatgpt-projects; retry writes once, then Contents API; verify branch.
6. No locks/threading; leave PR #2/#3/#4 untouched; files under 1,500 words; no secrets.
7. Finish first unfinished unit; never stop/message other chats.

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
40. [DONE] Cross-audited D-INT scope/dependencies across register, contract, spec, packet and matrix; corrected T5/T6 sequencing, T4/T6 attribution, D-INT-05 scope and T8 baseline/golden wording. Gates unchanged; NOT RUN (`6a4a7b93`).
41. [DONE] T1–T9 gates reconciled: T5=D-INT-03; T6=D-INT-01/02+T2; T4/T6 independent. T9 integrity retained; currentness/provenance gated. NOT RUN (`54b226e3`).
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
53. [DONE] Manifest→receipt→report: coordinator omits optional digest; formatter accepts mappings, not receipts; tests helper-only. No end-to-end path; NOT RUN.
54. [DONE] Publication audit: store definition + test callers only; attempt idempotency exists, payload identity/receiver acknowledgement do not. T7 BLOCKED; NOT RUN (`661e058e`).
55. [DONE] Reconciled Unit 54 across owner packet, matrix and T7/T8 inventory; gates preserved (`83c2d1ec`). NOT RUN.
56. [DONE] D-INT-04 contract/register cross-check; proposal wording only; T7 BLOCKED; T8 bytes NOT CAPTURED/golden BLOCKED. NOT RUN.
57. [DONE] T8 pins match `1b0e8fa`; formatter/tests drift at `06497fc`, spec at `7273c6a`; snapshot is not current compatibility proof; NOT RUN.
58. [DONE] T8 historical/current wording aligned across baseline/spec/inventory/matrix/contract; bytes NOT CAPTURED; golden BLOCKED.
59. [DONE] Owner packet/register reconciled; source recorded, bytes NOT CAPTURED; gates unchanged.
60. [DONE] D-INT-04/T8 packet/register/INDEX cross-check; source/bytes distinction preserved.
61. [DONE] T8 inventory/matrix audited; D-INT-04 does not gate recording historical pins; T7/T8 golden gates preserved; NOT RUN.
62. [DONE] T8 baseline/spec cross-checked; historical wording and active blob prefixes corrected; pins unchanged; bytes NOT CAPTURED; golden BLOCKED; NOT RUN.
63. [DONE] Audited active T8 manifest-line delta; compatibility unresolved; no capture.
64. [DONE] Reconciled additive field across owner packet/register/inventory; gates unchanged.
65. [DONE] Audited formatter digest branches vs tests/spec; three examples asserted, other edge classes untested. Source-only.
66. [DONE] Reconciled digest edge coverage in inventory/matrix; gates unchanged.
67. [DONE] Reconciled owner packet/register digest coverage; gates unchanged.
68. [DONE] Separated T8 digest tests, source behavior and golden-byte evidence; NOT RUN.
69. [DONE] Historical/active formatter diff: manifest additions only; prior logic unchanged; two tests added. NOT RUN.
70. [DONE] Owner-facing T8 compatibility wording reconciled; no approval inferred.
71. [DONE] T8 byte-baseline wording; no capture.
72. [DONE] D-INT-04 split into baseline, version and capture gates; no choices inferred.

73. [DONE] First product slice plan: dependency-free mobile task intake, explicit source/file review, disabled Run boundary; no runtime/host selection.
74. [DONE] Implementation preflight: exact files/workflow triggers and approval gate checked; no source edits or Actions/deployment.
75. [DONE] Owner-approved Slice 1: editable task draft, bounded selected-file metadata inventory, disabled Run, illustrative copyable handoff; static checks only, no execution/browser/device proof.
76. [NEXT] Review exact Slice 1 commit and diff, static checker/tests and accessibility/security boundary; fix only in-scope defects. No Actions/deploy/device/Python run or later-slice authorization.
