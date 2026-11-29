# NEXT TASK: PocketCode — do not lock the journal with threading

## CI follow-up CLOSED (VERIFIED 2026-11-29 by Grok, Actions API and job log)
- Actions run #77 / 46007181395 for exact SHA `208a9ee2aedc1396754578164f01a8770cb9d109`: jobs `unittest-head` and `unittest` both SUCCESS.
- `unittest-head` log: `Ran 280 tests in 0.431s` then `OK`. That is the exact-head suite only.
- The `unittest` job is a different set of suites (26, 22, 27, 59, 31, and 266). Do not describe that job as 280 tests.
- Python on the exact-head log line was not re-copied here. Environment claims beyond the two job names and the 280-count line stay as recorded in the previous checkpoint.
- This run does not prove a phone, Pyodide, adapter, or CASE acceptance.

## WITHDRAWN: threading.RLock proposal
The proposal at `2fe68014dd1ff0d0a5a51043e451f23fb31813b9` (add `threading.RLock`, plus a test that pauses `append` mid-mutation) is withdrawn. Do not implement it.

Reason, already decided in this repo: `AI_COLLAB/RESEARCH_PASS_2026-11-16_PYODIDE_CONCURRENCY_OUTBOX_CI_TRUST.md` records that the Pyodide 0.27 / 314 compatibility page says `threading` is included but not functional, and it withdraws a shared `threading.Lock` for the Pyodide profile. The portable baseline is one synchronous owner. A Web Worker is a separate global, not a second thread sharing the journal object.

`scripts/event_journal.py` at `2fe68014` does not import `threading`. `append` does not call back into the journal. On one thread, `receipt_snapshot` cannot observe the gap between `_sequence += 1` and the list append unless something re-enters, and nothing in this method does.

## Replacement unit (not started)
Synchronous single-owner snapshot semantics only.

1. Do not import `threading`, `multiprocessing`, or locks. Do not add a test that starts a thread or instruments `list.append` to pause.
2. The linearization point is the return of `append` and the return of `receipt_snapshot` on the same owner. A snapshot taken after `append` returns must include that event or quarantined conflict. A snapshot taken before the call must not.
3. Before writing a test, read `scripts/test_event_journal.py` far enough to see whether that before/after pair already exists. Do not add a duplicate.
4. A future native adapter that truly shares one journal across host threads must supply its own synchronization outside this baseline. That requirement is UNKNOWN and is not this unit.
5. Cross-worker safety is message passing of immutable inputs and returned snapshots. Do not claim two workers share one `EventJournal`.
6. The callsite scan in the withdrawn task is still open: GitHub code search returning nothing is not proof there are no `create_receipt` callers. Scan before any receipt edit. At most two files in a commit.

No source or test file was changed by the commit that wrote this correction.
