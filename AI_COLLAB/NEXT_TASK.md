# NEXT TASK: PocketCode — synchronize journal mutation and receipt snapshot coherence

## CI follow-up CLOSED (VERIFIED)
- Actions run #77 / 46007181395 for exact SHA 208a9ee2aedc1396754578164f01a8770cb9d109: both unittest and unittest-head SUCCESS.
- Exact-head unittest-head log: 280 tests, OK (0.431s), Python 3.12.16 / Ubuntu. Run proves test suite only at this SHA, not adapter/device/CASE acceptance.
- STATE.md records this evidence.

## Remaining unit: journal coherence locking (model only)
Inspection at SHA 208a9ee:
- scripts/event_journal.py EventJournal mutable state is _events, _conflicts, _identity, _fences, _sequence. append performs validation/identity lookup then changes sequence and appends event/conflict separately. receipt_snapshot reads conflict sequence list, observation high-water, and accepted-event high-water in separate steps. advance_fence also mutates _fences without synchronization. Read-only properties return tuple snapshots but do not synchronize.
- INFERRED race: concurrent append/fence/snapshot can interleave across multi-step operations, so snapshots can observe inconsistent watermarks/conflict refs, and fence check/update can race. GIL is not a transaction or thread-safety contract.
- No code change yet: source files are large and GitHub connector offers whole-file replacement, not a surgical patch; full-file reconstruction is not allowed. Test file scripts/test_result_receipts.py is ~45KB, avoid rewrite.

## Exact proposed change (do when patch-capable path exists)
1. Add threading.RLock to EventJournal. Lock all mutable state read/write access: append's entire validation-through-commit critical section; advance_fence; receipt_snapshot; events/conflicts and sequence/watermark properties. Ensure nested read access remains safe (RLock or private unlocked helpers). Preserve current duplicate/conflict disposition, fence validation, sequence semantics and accepted-event high-water.
2. Prefer a small helper wrapper/private append implementation to minimize diff, but ensure validation + fence lookup + producer identity check + sequence increment + list/dict mutation stay atomic under the same journal lock.
3. Add deterministic coherence regression in scripts/test_event_journal.py: force a conflict append to pause between sequence increment and conflict list append via controlled instrumented list/append hook; assert receipt_snapshot blocks until append finishes and then sees coherent high-water/conflict sequence. Also exercise fence advance vs append with a barrier if safely deterministic. Do not rely on stress-only loops.
4. Keep locking in-memory only; do not imply cross-process persistence/atomicity. Store and journal locking are separate; no integrated receipt-store transaction is established.
5. Validation: run focused event-journal/receipt tests, then exact-head Actions unittest-head at commit SHA; log exact run, job, environment, test count. Until captured output, tests NOT RUN.

## Remaining caller migration scan
- Verified by test log: migrated receipt API tests pass at 208a9ee. GitHub code-search tool returned no matches (search/index limitation, NOT evidence of zero callsites).
- Before edits, scan all scripts callsites for create_receipt using journal_snapshot/legacy scalar kwargs and migrate if found, ≤2 files/commit. Don't change workflow, PRs, adapters or runtime.
