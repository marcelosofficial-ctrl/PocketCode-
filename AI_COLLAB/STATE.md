# STATE: PocketCode

Updated: 2026-12-27 after U944–U951. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U944 getAttributeNode `ed3daadb52837da6330430655e7aa58a5e953753`; U945 setAttributeNode `32ab97f8dae75121e340470ec9daf968cb8bd221`; U946 removeAttributeNode `af3a02e0ac71e549c3b86aa613d15dfcf0f8847a`; U947 getAttributeNodeNS `9a2e96e14a4d2614d678877d6f3e5cf602fcd2b7`; U948 setAttributeNodeNS `bca800890d9be52a3126d04b4a0dbf712696855e`; U949 lookupNamespaceURI `51346d30b0ab184e89db39c22813bcb0105574aa`; U950 isDefaultNamespace `c77a152c42c3162c52c45cfe85af73fc4a28bd28`; U951 createEvent `8bc4d7adb380ee1a827a5fb4c98f6c4e07606a84`. Prior batches U694–U943 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M944-01 through M951-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
