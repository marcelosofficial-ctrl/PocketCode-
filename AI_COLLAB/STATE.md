# STATE: PocketCode

Updated: 2026-12-27 after U920–U927. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U920 getAttributeNS `dc63f4764ad00e12681ca50bc8db12cd16f0f28f`; U921 setAttributeNS `bce5ec72d540bc07b72a5995bc017a162cd5e3fe`; U922 removeAttributeNS `ce30e6e15f324f5a57c6a7530bab230d6255a0f2`; U923 hasAttributeNS `86690425fa5e1805f089db5f21b771fb1d26fde0`; U924 nodeValue `400135dcaefb7c641f43820b58cf57eccbbc37cf`; U925 namespaceURI `b1847f8c382a1284a0aa818dfcf221f2be8bbeb7`; U926 localName `94f9ee2f2b785749b55952babc773af75de37fec`; U927 ownerDocument `69a464ba95d2ea240bb8146468341107764c908a`. Prior batches U694–U919 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M920-01 through M927-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
