DONE: Unit 45 — deterministic T1–T9 interoperability test-spec source audit.

Repository: marcelosofficial-ctrl/PocketCode-
Branch: `pocketcode-ai-workflow-director-research-2026-10-28`
Unit start HEAD: `2ddb7663904fb849fe9237cf549a3b4398e8baa1`.

Compared all nine proposed test cases with active-branch source seams and exact test methods. Added a source-pinned crosswalk while retaining T1–T9 names as future identifiers, not existing tests. Verified model-level coverage for manifest digest primitives; outbox reservation/retry; dispatch reconciliation; attempt-scoped projection; receipt revisions; artifact integrity; publication-result idempotency; and report verdict, escaping and bounds. Recorded precise gaps: manifest version/golden vectors and semantic reservation binding; correction parent across distinct attempts; cross-attempt current/history selection; coordinator forwarding of optional manifest digest; exact report-byte/format binding; format-1 golden bytes; authenticated producer provenance, host read-back and receiver proof.

Updated spec (1,465 words), INDEX, NEXT_TASK and START_HERE. No source/test implementation, owner decision, policy, authorization, PR or gate changed. No tests were run.

Commits:
- Spec: `7273c6a9efbfc7daa5f288fe62b046b9f3f8122d`
- INDEX: `abb6f9eac8662053baff9a5127c6344e7ba116f5`
- NEXT_TASK: `8652e954b04bd71f252727b6a53029b902fbd241`
- START_HERE: `2230d08df8dbb95ef0e06907ffc232549c5e6605`

Issue #1 remains OPEN; seven acceptance criteria unchecked; zero comments. D-INT-01..05 OPEN. C0 BLOCKED / INCOMPLETE. Tests/CI/device/host NOT RUN. PRs #2/#3/#4 untouched.

Next: Unit 46 — audit D-INT decision/evidence matrix source/test references and T1–T9 prerequisite/status boundaries against the active source crosswalk.
