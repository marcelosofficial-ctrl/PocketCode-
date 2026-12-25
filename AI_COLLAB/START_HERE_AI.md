# START HERE (AI chats): PocketCode
Updated 2026-12-24; T1–T7 and T9 model-only derivations complete. Authorized model-only track finished. T8 unauthorized. U244 paused backlog. Next step requires owner decision.

## Rules
0. Refresh queue; stale blockers are not evidence.
1. GitHub connector only; no coding workspace/handoff or other-chat messages.
2. One unit per continue; max 6 commits/25 calls.
3. Finish with DONE, SHAs and next step.
4. CI claims need run IDs; label VERIFIED/INFERRED/UNKNOWN/NOT RUN.
5. Ignore empty sources/ and .codex/.chatgpt-projects; retry once, then Contents API; verify branch.
6. No locks/threading; leave PR #2/#3/#4 untouched; files under 1,500 words; no secrets.
7. Finish first unfinished unit; owner-open decisions remain gates, not permission to guess.
8. Owner pre-authorizes relevant public web searches; do not ask again. Research permission does not authorize spend, account creation, provider workloads, external submissions or sharing private data.

## OWNER-AUTHORIZED INTEROPERABILITY TRACK — CURRENT PRIORITY

Owner selections: D-INT-01 B; D-INT-02 A; D-INT-03 A; D-INT-04 4A A / 4B B / 4C DEFER; D-INT-05 B. Owner authorized model-only derivation for T1–T7 and T9 extension, one unit per pass. No test edits or execution. All authorized units are complete. T9 report: `AI_COLLAB/CHATGPT_ISSUE1_T9_MODEL_ONLY_DERIVATION_20261224.md`; artifact binding to attempt/effect is enforced in the model; same filename cannot alias across attempts; digest/length/version/quarantine/latest-receipt gates reject mismatches; exact staging is idempotent. Real process provenance remains UNKNOWN. T8 unauthorized. Issue #1 remains OPEN. U244 is paused backlog, not completed or discarded. Next step is an owner decision (T8 golden-byte authorization, U244 resumption, or another explicit direction). Do not start unauthorized work.

## APPROVED QUEUE
1. [DONE] Grant-model tests: envelope identity, transition replay/order and outbox idempotence, event preservation and unknown-identity rejection. Exact-head Actions run 47030621343 passed 284 tests at 018be71.
2. [DONE — Issue #5 closed] Exact-head run 47030621343 (#82) verified SHA 018be711580cbdaafd7d340a8b020fa86288014e, Python 3.12.16, 284/284 tests; both jobs passed and mirror skipped. Later docs-only commits are not covered.

## BACKLOG (the project continues here when the list above is all DONE)
[unchanged historical backlog — see prior version or INDEX.md]
