# BOOT: PocketCode

## Identity
- Phone-first, provider-neutral Agentic Orchestration Control Plane for iOS and Android—not a generic mobile Python IDE.
- MVP: explicit paste/import → bounded execution → truthful evidence/artifacts → copyable report for any AI → corrected rerun as a distinct attempt.
- Repo: marcelosofficial-ctrl/PocketCode- (PUBLIC). Active branch: `pocketcode-ai-workflow-director-research-2026-10-28`. Fetch live HEAD; `main` is stale.
- Project name remains PocketCode. PR #2/#3/#4 are owner-controlled; do not modify.
- Code/tests: `scripts/`; CI: "PocketCode Python conformance tests"; docs: `AI_COLLAB/`.

## Hard constraints
1. $0 only: no paid account, host, provider, workload or billing (D-005/D-006).
2. Phone-first; never assume PC access. Work may begin from iPhone, Windows laptop or available AI cloud environment.
3. No runtime/provider/database/transport/storage/host selection beyond owner-approved no-spend PWA preview (D-004). GitHub Pages is a preview, not an execution sandbox.
4. Explicit user paste/import only; no clipboard polling, overlays or automatic capture.
5. Untrusted code requires disposable, externally constrained execution. Stock Pyodide/WASM is for trusted light tasks only.
6. Keep CommandId, EffectId, DispatchAttemptId, ExecutionId, ObservationSequence, ResultReceiptId/revision and PublicationAttemptId distinct. Unknown/degraded evidence never becomes PASS/FAIL by inference.
7. Preserve LOOP-01..14, CASE-01..16, D-IDs and OD-01..13 exactly.
8. PocketCode and RevDev remain separate: no copied code, evidence, acceptance IDs or release gates.
9. Public repo: never commit secrets, tokens or private data. Chat assertions are not proof.

## Read and resume
On every "continue" or chat restart, fetch BOOT.md, STATE.md, NEXT_TASK.md, CHECKPOINT.md and INBOX_chatgpt.md fresh. Verify live branch HEAD and latest five commits. Recover commits newer than CHECKPOINT by inspecting messages/changed paths and reconciling continuity before new work. Use INDEX.md to locate unit evidence. Never load a file over ~1,500 words whole. GitHub is durable source; chat memory is not authoritative.

## Working rules
- Follow START_HERE_AI.md as active queue/turn authority. One unit per "continue"; finish it before replying. Up to 25 GitHub tool calls and 6 small commits. Do not write an IN PROGRESS checkpoint first. Final commit updates CHECKPOINT.md and START_HERE_AI.md with DONE, commit SHAs and next step. Next "continue" begins the next unfinished queue/backlog item.
- Use the GitHub connector for all repository reads/writes. The owner has standing authorization for relevant public web research; no repeat permission prompt is needed. Do not use web search to access or replace private repository contents. No Work/Codex/coding-workspace handoff, agent mode, autonomous loops or messages to other chats. If a GitHub route fails, retry then use Contents API and verify branch.
- Commit before summarizing. Re-fetch branch/file SHAs after concurrent writes or rejected updates. One lead writer per shared task; see `kit/docs/WORK_PROTOCOL.md` sections 11–13.
- CI claims must include exact run ID, SHA, branch, jobs, environment and test totals. Use VERIFIED / INFERRED / UNKNOWN / NOT RUN accurately.
- Move/archive rather than delete; log moves in MOVES.tsv.

## Collaboration
ChatGPT leads continuity, evidence reconciliation and acceptance architecture. Claude reviews assigned tasks; Gemini independently audits security/specs. One writer per shared task; reviewers use disjoint files or review-only branches. Laptop changes are invisible until committed/pushed; cloud changes do not update local checkouts. Preserve local uncommitted work and avoid destructive sync. Windows is needed only for local OS/runtime, terminal, builds or device tooling; never claim local validation without captured output.
