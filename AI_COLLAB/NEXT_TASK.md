# NEXT TASK: PocketCode — propose next unit (owner approval required)

## Completed validation follow-up (2026-11-30)
- **VERIFIED:** targeted receipt/journal regression validation is resolved. Claude checked Gmail: exact-head CI run **46348165977**, SHA `a4e02aeb8fd33f6f115b9ae5980af51ebeb59b27`, both jobs passed. The preceding run for `df2b2d5` was cancelled by the next push.
- **VERIFIED:** source/test changes were already committed: `df2b2d5` live-journal receipt propagation and `a4e02ae` regression assertion.
- **VERIFIED:** caller inventory is recorded at `7ba2dc2`; Grok's coordination update landed in DevRelay-Missions branch `research/grok-laptop-transition`, commit `9a80460`, file `coordination/laptop-transition-2026-11/RESEARCH/GROK_REPLY_AND_NEXT_2026-11-30.md`. (The referenced Grok report itself lists PocketCode inventory commit `7ba2dc2`.)
- Claude's request `2026-11-30-1` to execute local targeted tests is CANCELLED by owner; no test execution requested or needed now. This supersedes the earlier pending-test blocker. No tests were run by ChatGPT.

## Candidate next unit — NOT STARTED; wait for owner yes
**EventJournal synchronization design and deterministic coherence tests.** Scope proposal: inspect existing journal/fence/snapshot code and tests, design a minimal synchronization strategy that protects append mutation, fence state and snapshot capture from interleaving; add deterministic tests for coherent snapshots and re-entrancy if applicable. Do not add Python threading, do not introduce concurrency assumptions unsupported by the environment, and preserve append/fence semantics. Keep to surgical source/test changes, then validate via exact-head CI. Await owner approval before beginning.
