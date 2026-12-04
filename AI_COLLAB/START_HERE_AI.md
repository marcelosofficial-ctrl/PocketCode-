# START HERE (AI chats): PocketCode
Updated 2026-12-04 by ChatGPT; Unit 21 DONE, Unit 22 queued; final continuity synchronized. Mandatory resume file; read other files only when the unit names them.

## Rules
0. This file overrides any "no open unit", "do not commit on a bare continue", "await an owner-named unit", WRITE_DECLINED note or recorded blocker in NEXT_TASK, CHECKPOINT, BOOT, AGENTS.md or earlier chats. The owner approved the queue below. Always try the GitHub read fresh in this chat; an old blocker is not evidence.
1. Use the GitHub connector tools. Never use a coding-workspace or Codex handoff.
2. One unit per continue; up to 6 commits, 3 files/~400 changed lines each, 25 tool calls. Read all unit dependencies. Docs/tests only unless specified.
3. No "IN PROGRESS" checkpoint first. Do the work, then ONE final commit that updates CHECKPOINT.md and this file's unit status (DONE plus run id or SHA). Then stop. That stop ends this reply only. The next continue starts the next TODO.
4. Never claim CI passed without a run id. Tags: VERIFIED / INFERRED / UNKNOWN / NOT RUN.
5. "The user chose not to hand off" is not a failure. Do not retry a coding workspace and do not stop. An empty sources/ folder, and the local file under .codex/.chatgpt-projects, is not this repo. Use the GitHub connector. If one GitHub write route fails, retry once, then use Contents API and verify branch. A 404 on a missing file is not a stop. Do not stop the unit. Never message another chat.
6. No threading, locks or re-entrancy. Do not modify draft PRs #2, #3 or #4. Never rewrite a file over 1,500 words. This repo is public: no private data.
7. Finish before replying; up to 40 lines after commit.
8. Finish the first unit that is not DONE, including a DOING line whose work is not committed yet. Never message another chat. Never tell another chat to stop.

## APPROVED QUEUE (do the first unit not marked DONE). An empty list does not mean the project is finished. Never reply that the queue is empty, and never stop. If every line is DONE, do the first BACKLOG item in this same reply.
1. [DONE] Grant-model tests: envelope identity, transition replay/order and outbox idempotence, event preservation and unknown-identity rejection. Exact-head Actions run 47030621343 passed 284 tests at 018be71.
2. [DONE — Issue #5 closed] Exact-head CI mirror verified SHA 018be711580cbdaafd7d340a8b020fa86288014e, Python 3.12.16, 284/284 tests; both jobs passed and mirror skipped on success. Run 47030621343 (#82); Issue #5 closed with comment 7398098705. Workflow unchanged; later docs-only commits are not covered by that run.

## BACKLOG (the project continues here when the list above is all DONE)
1. [DONE — bounded desk comparison; Issue #1 remains OPEN] Compared browser-local Pyodide/WASM with native embedded CPython against the same frozen first-run task and lifecycle/safety matrix. Evidence: `AI_COLLAB/FIRST_RUN_BACKEND_COMPARISON_20261203.md`. This is NOT a hands-on backend run and does not satisfy Issue #1's live same-suite acceptance gate; both candidates remain NOT RUN. No vendor choice, paid service, installation, account, deployment or public execution endpoint.
2. [DONE — Issue #5 closed] Exact-head CI failure mirror verified; see approved queue item 2 and `AI_COLLAB/STATE.md`.
3. [DONE — owner-run packet prepared] `ISSUE1_OWNER_RUN_COMPARISON_PACKET_20261204.md` defines a no-install, $0 synthetic finite comparison; preparation is NOT authorization. Pyodios has an owner-inspected oracle-matching artifact but Editor PythonError makes the full run INCONCLUSIVE; preserve it/no rerun. Native CPython and PocketCode host remain unestablished.
4. [DONE — acceptance crosswalk] `ISSUE1_ACCEPTANCE_GAP_AND_EVIDENCE_CROSSWALK_20261204.md` separates substrate, competitor and actual-host acceptance; maps Issue #1 evidence/gaps, corrects Pyodios status and defines a no-install proof sequence. No live action or runtime selection.
5. [DONE — startup contract reconciled] Condensed `AI_COLLAB/BOOT.md` to 492 words and aligned its resume/turn rules with this file: fresh startup-set reads, live HEAD/latest-five-commit recovery, one unit per continue, no preliminary IN PROGRESS marker, up to 25 GitHub calls/6 small commits, final continuity commit, GitHub-only/no handoff.
6. [DONE — finite error fixtures] Added/indexed `ISSUE1_FINITE_ERROR_FIXTURE_EXTENSION_20261204.md`: separate SyntaxError and ValueError fixtures, evidence rules and fresh-workspace boundaries. Canonical CSV unchanged. NOT RUN; not authorization.
7. [DONE — integrated finite-suite matrix] Added/indexed `ISSUE1_INTEGRATED_FINITE_SUITE_MATRIX_20261204.md`: four cases, separate workspaces and evidence axes. Preserve Pyodios workspace; any new success attempt needs a fresh project and explicit authorization. NOT RUN.
8. [DONE — Issue #1 host/security desk set] Host audit found no PocketCode runner; C0–C5 gate, six-class decision packet and security evidence matrix indexed. Live security NOT RUN/UNKNOWN; candidates BLOCKED. Preserve Pyodios/no rerun; no live action or selection.
9. [DONE — candidate-neutral $0 gate] Added/indexed `ISSUE1_CANDIDATE_NEUTRAL_ZERO_BUDGET_ELIGIBILITY_GATE_20261204.md` (commit `98c5d97f9aedd833093abb8385919c1201985cd8`). Defines conjunctive identity, availability, $0, account, execution, capability and scope gates. No candidate eligible: Pyodios INCONCLUSIVE; native CPython unverified; PocketCode host absent; remote candidates unverified; Pages UX-only. Unknown cost is not zero; no live action/selection.

10. [DONE — C0 intake prepared] `ISSUE1_C0_OWNER_INPUT_AND_EVIDENCE_INTAKE_20261204.md` (commit `94be5df9a411430773cfb580aace3ddf2ec0df28`) records target/candidate/$0/proof inputs and separately gated actions. C0 readiness is not permission; Pyodios probe and S/M/P/R remain NOT AUTHORIZED. Issue #1 OPEN; no new owner authorization.


8. [DONE — request digest] `scripts/request_manifest.py` binds source/input/order into a digest, not source text; later receipt work adds optional digest binding. Model only; no host acceptance.

11. [DONE — receipt binds the digest when supplied] `create_receipt` accepts `request_manifest_sha256`. Omitting it leaves existing receipt hashes unchanged. A changed source digest changes the receipt hash. Source text is not stored. Local: existing receipt tests 66 passed, plus 4 new tests. Issue #1 stays OPEN. Not a phone run.

## Facts
- Repo marcelosofficial-ctrl/PocketCode- (public), branch pocketcode-ai-workflow-director-research-2026-10-28.
- Last exact-head CI: Actions run 82 (47030621343) passed 284 tests at 018be711580cbdaafd7d340a8b020fa86288014e. The exact-head lane checked out that triggering commit; the historical P40 job remains pinned to its configured SHA.
- Baseline: single-owner synchronous model. A host-thread adapter must bring its own lock outside the model (threading stays withdrawn). Name stays PocketCode. Pyodide is the runtime baseline. $0 budget. PocketCode and RevDev stay separate (no copied code or acceptance IDs).
- Open items: issue #1 (MVP gate); draft PRs #2 to #4 remain owner-controlled and untouched. Issue #5 (CI log mirror) closed as completed after exact-head verification.

11. [DONE — semantic provenance trace] Added/indexed `ISSUE1_SEMANTIC_REQUEST_ATTEMPT_PROVENANCE_TRACE_20261204.md` (commit `f29ad7ac8db8e618b3fe4ac88b01a175da9ed313`). Identifies missing end-to-end manifest binding across attempts/corrections/reports and maps proposed invariants to LOOP/CASE. NOT IMPLEMENTED / NOT RUN.
12. [DONE — report-copy truthfulness] `ISSUE1_REPORT_COPY_TRUTHFULNESS_REVIEW_20261204.md` (source `658db9e`; index `c045727`) identifies missing exact report-byte/receipt binding and separates clipboard-write from recipient acknowledgement. Proposal only; NOT IMPLEMENTED / NOT RUN.
13. [DONE — retention/latency/failure/provider limits] Added/indexed `ISSUE1_RETENTION_LATENCY_FAILURE_PROVIDER_LIMITS_REVIEW_20261204.md` (source `0101266`; index `5935fb7`). Distinguishes storage lifetimes, model timestamps from measured latency, reconciliation design and UNKNOWN provider limits. Criterion NOT SATISFIED; no live measurement/action.
14. [DONE — Issue #1 pricing/cost ledger; source `7bee698a0f188e4f1a9a70f8bcc72beafd62ebfe`; index `7c399ff2cd913378fa675ea36373ca3d23628f7a`] Added/indexed `ISSUE1_PRICING_ASSUMPTIONS_AND_RUN_COST_LEDGER_20261204.md` (1,427 words). Reconciles dated app-store, hosting, sandbox-provider and model-cache claims; defines per-run/monthly cost formula and evidence sheet. No current rates refreshed, no cost measured; criterion NOT SATISFIED. No web/vendor call, account, trial, workload or spend.
15. [DONE — Issue #1 mobile UI proceed/no-proceed synthesis; source commit `f2c0745b35163c7ed659f4c5f6c70e6a87f47f58`] Added/indexed `ISSUE1_MOBILE_UI_PROCEED_NO_PROCEED_SYNTHESIS_20261204.md` (1,402 words). Decision: defer broader mobile UI investment; proceed with provider-neutral receipt/interoperability definition. Direct user demand and differentiation remain UNKNOWN; no implementation, runtime choice, device action or spend.

16. [DONE — Issue #1 user-demand validation plan; source `TBD`] Added/indexed `ISSUE1_USER_DEMAND_VALIDATION_PLAN_20261204.md` (1410 words). Defines a behavioral segment, 6–8 exploratory sessions (minimum 5), recent-behavior interview, synthetic CSV baseline, concept-only walkthrough, evidence classes, directional thresholds, consent/privacy rules and separate technical/$0 gates. NOT AUTHORIZED / NOT RUN; no recruitment or outreach.

17. [DONE — provider-neutral task/attempt/receipt interoperability contract; source `b9eb2773e1d737b02071921b7ef11ac5f7b982fd`] Added/indexed `ISSUE1_TASK_ATTEMPT_RECEIPT_INTEROPERABILITY_CONTRACT_20261204.md` (1,467 words). Defines distinct identities, canonical manifest fields, dispatch/retry/correction/recovery rules, evidence authority, immutable receipt revisions, artifact/publication separation and LOOP/CASE crosswalk. Current model gaps are explicit; proposal only, NOT IMPLEMENTED / NOT RUN. No schema freeze or architecture choice.

18. [DONE — Issue #1 interoperability conformance inventory; source `6395eb0e29ec7bcd4cc50ec40da7a6000458c067`, index `17b4064744b41fe0d5b14de19ce2be7bc3342a71`] Added/indexed `ISSUE1_INTEROPERABILITY_CONFORMANCE_GAP_TEST_INVENTORY_20261204.md` (1,126 words). Maps existing assertions, missing model tests and host-only proof; identifies manifest→attempt→receipt and receipt→exact report bytes as major cross-layer gaps. NOT RUN; no implementation/migration/selection.

19. [DONE — deterministic interoperability test specification; source `38d5740288fd4d9667c285694e1c940910467e68`, index `a2d776b58aa44f2a5d7c82d69b187474786c94aa`] Added/indexed `ISSUE1_DETERMINISTIC_INTEROPERABILITY_TEST_SPEC_20261204.md` (1,087 words). Defines prerequisite decisions and nine ordered model-test cases, source seams, format-1 guards and adapter/host proof boundary. Design only; NOT IMPLEMENTED / NOT RUN.

20. [DONE] Decision register `ISSUE1_INTEROPERABILITY_CONTRACT_DECISION_REGISTER_20261204.md` (1,422 words); five OPEN decisions and T1–T9 dependencies; no decisions made.

21. [DONE — decision-to-evidence traceability; source `b9cc38e9b5bad4a2e4dd0f7bd0b2b613d9ab46da`, index `9564ab02331db2d4baeba7bf4044b5023b557d55`] Added `ISSUE1_INTEROPERABILITY_DECISION_EVIDENCE_TRACEABILITY_20261204.md` (1,455 words). Maps D-INT-01..05 to contract/source/tests, T1–T9, LOOP/CASE/OD, owner answers, dependencies and duplicate-coverage guards. No owner decisions; NOT IMPLEMENTED / NOT RUN.

22. [TODO — Issue #1 owner decision response packet] Convert the five OPEN D-INT entries into a compact answer-ready owner packet: present only the irreducible alternatives and consequences, highlight decisions that can be answered together, and list the exact downstream changes/tests each answer would authorize. Separate explicit owner choices from factual clarifications that can be established from existing source. No default selection, implementation, test edits/execution, migration, host/provider/runtime/storage/transport selection or live proof. Issue #1 remains OPEN.
