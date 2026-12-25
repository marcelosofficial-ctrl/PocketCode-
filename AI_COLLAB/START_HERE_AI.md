# START HERE (AI chats): PocketCode
Updated 2026-12-24; T7 model-only derivation complete; next authorized unit T9 extension (model-only). U244 paused backlog. T8 unauthorized.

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

Owner selections: D-INT-01 B; D-INT-02 A; D-INT-03 A; D-INT-04 4A A / 4B B / 4C DEFER; D-INT-05 B. Owner authorized model-only derivation for T1–T7 and T9 extension, one unit per pass. No test edits or execution. T1–T7 reports exist. T7 report: `AI_COLLAB/CHATGPT_ISSUE1_T7_MODEL_ONLY_DERIVATION_20261224.md`; publication must bind exact rendered payload (or digest+length) from immutable receipt projection + format; same key+identical payload replays; changed payload/receipt/format conflicts per decided key scope; new key may copy without execution; no source leaks. Concrete key scope and golden bytes remain UNKNOWN. T8 unauthorized. T9 is next. Issue #1 remains OPEN. U244 is paused backlog, not completed or discarded.

## APPROVED QUEUE
1. [DONE] Grant-model tests: envelope identity, transition replay/order and outbox idempotence, event preservation and unknown-identity rejection. Exact-head Actions run 47030621343 passed 284 tests at 018be71.
2. [DONE — Issue #5 closed] Exact-head run 47030621343 (#82) verified SHA 018be711580cbdaafd7d340a8b020fa86288014e, Python 3.12.16, 284/284 tests; both jobs passed and mirror skipped. Later docs-only commits are not covered.

## BACKLOG (the project continues here when the list above is all DONE)
[unchanged historical backlog — see prior version or INDEX.md]
