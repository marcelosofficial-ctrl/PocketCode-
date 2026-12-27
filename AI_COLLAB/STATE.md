# STATE: PocketCode

Updated: 2026-12-26 after U788–U792. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U788 pageXOffset `92207c9c470e5ddfac80b3dc6e3fecaa12c7d6a6`; U789 pageYOffset `6b3430d6673cd91b1daa2fd60b6d2be03038a22a`; U790 screenLeft `5043ec2411ca617607b8a63260e606eaeaf30d75`; U791 screenTop `5ae7c30411b23efc6abe6ad9309d7faa8461ef03`; U792 visualViewport `e26aebbf5bf7fae39c42b3701e4e457b304f4437`. Prior batches U694–U787 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M788-01 through M792-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

## Current gates
- Issue #1 remains OPEN with seven unchecked acceptance criteria.
- WP-08/WP-09 remain BLOCKED. No host/runtime selected.
- G2 units are source-pinned audits; M-proposals owner-gated. Current tests NOT RUN.
- D-01..D-04 remain owner decisions. D-INT selections recorded.

## Product and hard constraints
- Phone-first, provider-neutral, $0 only. GitHub Pages is preview only.
- Explicit paste/import only. Untrusted code needs external constraint.
- Preserve distinct IDs. Unknown evidence never becomes PASS/FAIL by inference.
- PocketCode and RevDev remain separate. No secrets. Stay on this branch.

## Repository and CI
- Active branch `pocketcode-ai-workflow-director-research-2026-10-28`. Always fetch live HEAD.
- Latest known green static run: 51700581396 on 9230ee7 (549 tests OK). Does not execute user code. No current-tree execution evidence claimed.

## Owner research authorization
Public web research is pre-authorized when useful. It does not authorize spend or private-data disclosure. Owner authorized progression past the prior model-only stop and multi-unit documentation passes.

## Owner-selected D-INT decisions
D-INT-01 B; D-INT-02 A; D-INT-03 A; D-INT-04 4A A / 4B B / 4C DEFER; D-INT-05 B.
T1–T9 complete. Next G2 boundary audit.
