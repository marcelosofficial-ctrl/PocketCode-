# Receipt caller inventory

**Branch:** `pocketcode-ai-workflow-director-research-2026-10-28`
**Tree searched:** `68ec33c836a7af2d34c86586b3cdbe251b7f629f`
**Method:** downloaded every `scripts/*.py` blob at that tree and searched the text. This is not GitHub code search. Code search on the default branch is not evidence.
**Code changed:** none.

## Callers

| Symbol | Where | Role |
|---|---|---|
| `ResultReceiptStore.create_receipt` | `scripts/result_receipts.py` line 430 | The only definition. Optional `journal`. If `journal` is omitted, watermarks are 0 and conflict sequences are empty. If passed, it must be a live `EventJournal`; the snapshot is taken inside this method. |
| `FakeCoordinator.create_result_receipt` | `scripts/fake_coordinator.py` line 407 | The only non-test caller. It calls `create_receipt` at line 440 and does **not** pass `journal=self.journal`. |
| Tests | `scripts/test_result_receipts.py`, `scripts/test_fake_coordinator.py` | Call one of the two functions above. Direct store tests that need journal evidence pass `journal=` themselves. |

No other file under `scripts/` contains `create_receipt` or `create_result_receipt`.

## Contract gap

VERIFIED from those two functions: the coordinator path records empty journal watermarks even though `self.journal` exists and was already used to build evidence refs. The same-thread snapshot test in `test_event_journal.py` does not cover this path.

Do not treat that as permission to add `threading`. The next code change, if the owner wants the gap closed, is one argument: pass `journal=self.journal` from `create_result_receipt`, plus one assertion that the stored watermarks match a snapshot taken from that same journal. Run the receipt and coordinator tests before calling it done. Not done here.

## Not claimed

Phone, Pyodide, and Actions were not run for this inventory.
