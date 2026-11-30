# NEXT TASK: PocketCode — one journal argument, not another search

## Closed
Caller inventory at tree `68ec33c` is written in `AI_COLLAB/RECEIPT_CALLER_INVENTORY_2026-11-29.md`.
The only non-test caller is `FakeCoordinator.create_result_receipt`. It does not pass `journal=` into `create_receipt`, so that path stores empty watermarks.
Do not repeat the search. GitHub code search remains useless for this branch.

Snapshot regression remains `02e1c7b` (30 tests, off-laptop Python 3.10, Actions NOT RUN for that commit).
Run #77 / 46007181395 is 280 tests on `unittest-head` at `208a9ee` only.
`threading.RLock` stays withdrawn.

## Next code unit
Pass `journal=self.journal` from `create_result_receipt` and add one assertion that the stored watermarks match that journal's snapshot. Run `test_result_receipts.py` and `test_fake_coordinator.py` before claiming success. No Android tools. No locks.
