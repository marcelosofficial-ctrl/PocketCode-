# NEXT TASK: PocketCode — validate journal propagation regression

## Completed source/test change (NOT YET TEST-VERIFIED)
- Commit `df2b2d5f19c18270732b0f3c18b1999d22db6920`: FakeCoordinator.create_result_receipt passes `journal=self.journal` into ResultReceiptStore.create_receipt, deriving receipt evidence from the live journal.
- Commit `a4e02aeb8fd33f6f115b9ae5980af51ebeb59b27`: coordinator receipt regression asserts observation high-water, accepted-event high-water and conflict sequences match the scoped live journal snapshot.
- **VERIFIED by source/test blob SHA:** current branch still serves coordinator source blob `6d1b82b911a46963d571f1b78d5e64eaa816df72` and regression test blob `bbfb8461855cb92360dbd3c3ee52e6b5c3aaa271`; the assertion checks all three snapshot values before adding a conflicting duplicate event.

## Current validation state
- **NOT RUN:** `scripts/test_result_receipts.py` and `scripts/test_fake_coordinator.py`; this session has GitHub read/write tools but no repository execution environment.
- **VERIFIED:** live active-branch HEAD is `36894569c6c1701f63637f6132ddfd33250f41df`. Latest five commits: `3689456`, `a0526b4`, `8d7ab9f`, `24374fe`, `4156af0`. The latest commits are documentation/checkpoint/handoff only; source and test blobs above remain the intended test target.
- **VERIFIED:** no commit status checks or workflow runs are associated with `4156af0` or `3689456`.
- **VERIFIED:** workflow supports `workflow_dispatch`, but the connected GitHub toolset exposes no dispatch action and generic GitHub fetch is GET-only. Do not alter source/workflow merely to manufacture a trigger.
- **HANDOFF OPEN:** `INBOX_claude.md`, message `2026-11-30-1`, asks Claude to run both targeted test modules against `4156af0` (the exact source/test tree) and return captured output/environment/totals. No reply was present at this recovery check; no edits requested.

## Exact next step
Obtain captured targeted-test output from Claude or another approved runnable environment at `4156af0` (or verify the source/test blobs are unchanged at the tested later docs-only HEAD). Inspect failures and fix only this unit. Then verify exact-head CI if authorized and available. Record exact SHA and output; do not mark tests PASS until verified. No Android tools, locks, adapters or workflow edits.
