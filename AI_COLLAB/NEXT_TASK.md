# NEXT TASK: PocketCode — validate journal propagation regression

## Completed source/test change (NOT YET TEST-VERIFIED)
- Commit `df2b2d5f19c18270732b0f3c18b1999d22db6920`: FakeCoordinator.create_result_receipt passes `journal=self.journal` into ResultReceiptStore.create_receipt, deriving receipt evidence from the live journal.
- Commit `a4e02aeb8fd33f6f115b9ae5980af51ebeb59b27`: coordinator receipt regression asserts observation high-water, accepted-event high-water and conflict sequences match the scoped live journal snapshot.
- Static review confirms the regression assertion is placed immediately after the three expected evidence refs/digests and before a deliberately conflicting duplicate event is appended. No lock, adapter or device changes.

## Current validation state
- **NOT RUN:** `scripts/test_result_receipts.py` and `scripts/test_fake_coordinator.py`; no repository execution environment is available in this ChatGPT session.
- **VERIFIED:** active branch HEAD is `4156af0e11b83e163d6196b44bc786fdf6cb0dca`. No status checks or workflow runs are associated with it.
- **VERIFIED:** existing workflow runs on branch pushes only when `scripts/**` or `.github/workflows/pocketcode-python-tests.yml` changes (or via manual `workflow_dispatch`). The checkpoint-only commit did not trigger it. No Actions-dispatch tool is exposed here; do not alter source/workflow merely to manufacture a trigger.
- **HANDOFF OPEN:** `INBOX_claude.md`, message `2026-11-30-1`, asks Claude to run both targeted test modules against the exact HEAD and return captured output/environment/totals. No edits requested.

## Exact next step
Obtain captured targeted-test output from Claude or another approved runnable environment. Inspect failures and fix only this unit. Then run/observe the exact-head CI workflow if authorized and available. Record exact SHA and output; do not mark tests PASS until verified. No Android tools, locks, adapters or workflow edits.
