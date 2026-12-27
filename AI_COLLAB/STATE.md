# STATE: PocketCode

Updated: 2026-12-27 after U960–U967. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U960 isConnected `4b73dcb091af4e2fc3afd2186e80f32876db0617`; U961 specified `acf6bfea1dbb3b418e159d55bbc6cd1901d40e30`; U962 getElementsByTagNameNS `6d3664978e1fe9964820c75a0555842bd38c5750`; U963 createAttribute `2d56712853269fbf3cf1f74450c5350bb851dbff`; U964 createAttributeNS `fa4ef226b3b02767bcfd7275d129541040ab6550`; U965 toggleAttribute `0ea2815a74a5750e3df7a4c61602bb18b2cf971e`; U966 getAttributeNames `0dc34390dd631dd4d00e5b7e06f996b7aa96c1dd`; U967 hasAttributes `3a6b4e9b693135d559adcf6153b689aea3976e8e`. Prior batches U694–U959 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M960-01 through M967-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
