# STATE: PocketCode

Updated: 2027-01-01 after U1042–U1047. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U1042 WebSocket `ea248e323677854f3815dfccfde5e9ce7476ef1b`; U1043 EventSource `47e9ba06c7f14d03a3c555ff930f65fd718ce0fb`; U1044 RTCPeerConnection `f239d29030a50551504a22e1f40098e9ceb63a29`; U1045 getUserMedia `5861229b8660c80f646e0d67241087fcd3bc2c75`; U1046 MediaStream `2b4a14835746e08fef0467ea4886bcc4c90b80c4`; U1047 MediaRecorder `26e58b00718f619e09faffaa1c7ba87989d0bf3e`. Prior batches through U1041 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M1042-01 through M1047-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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

## 2026-12-28 v1 web app
Built in `docs/` (D-V1 in DECISIONS.md). Desktop Chromium only; phones NOT RUN; not published. Handoff: `docs/HANDOFF.md`.
