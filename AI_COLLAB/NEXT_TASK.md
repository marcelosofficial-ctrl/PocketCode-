# NEXT TASK: PocketCode — validate journal propagation regression

## Completed source/test change (NOT YET TEST-VERIFIED)
- Commit `df2b2d5`: FakeCoordinator.create_result_receipt now passes `journal=self.journal` into ResultReceiptStore.create_receipt, so its receipt snapshot derives from the live journal rather than defaulting to empty watermarks.
- Commit `a4e02ae`: existing coordinator receipt test now compares receipt observation/accepted-event high-water values and conflict sequences against `self.journal.receipt_snapshot(effect-1, attempt-1)` after the 3 accepted reserve/claim/dispatch events.
- This narrowly covers the known caller gap. No locks, no adapter/device changes, and no caller inventory repeat.
- **NOT RUN:** `scripts/test_result_receipts.py`, `scripts/test_fake_coordinator.py`, and CI. GitHub tool access can commit files but no executable test environment/workflow dispatch was available in this pass. Do not mark tests PASS until captured output.

## Exact next step
Run both test files locally on laptop or an approved runnable environment; inspect failures and fix only this unit. Then trigger/observe exact-head CI if authorized and available. If tests pass, record exact output/CI SHA and move to next receipt-flow unit. No Android tools, no locks.
