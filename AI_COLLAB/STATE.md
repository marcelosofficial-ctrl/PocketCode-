# STATE: PocketCode

Updated: 2026-12-26 after U666–U674. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U666 pageLeft `b28f6402e2c99971f904c66ea78f9d22bf6663bc`; U667 AudioWorklet `5f0a5a91cc3e6501d9cabf767e1bb42dd6bd6c1a`; U668 cancelVideoFrameCallback `0d6ed92485a0a039f84424d6216b9c499d8e3431`; U669 PaymentRequest `22ca16a3373c5e0ca7ee0a7282e32e4e8e882815`; U670 navigator.credentials `ed556a152c453699819695d74acad6a20f2378e0`; U671 history.pushState `2b91b497e46599a8a92e0526123d5f55a9ac5ae1`; U672 history.replaceState `c6488b5988c9f757b15d13113a29d5d666ed0176`; U673 EyeDropper `c2348cbe32cca90193fe3e53af65711161ca3727`; U674 BarcodeDetector `050875576715e7a0697de79b2b36d47c25bc756f`. U675 was not issued because a scheduler.postTask file already exists. `Worker(` is forbidden and does not spell `AudioWorklet`. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M666-01 through M674-01 remain owner-gated. Issue #1 OPEN. Next: PublicKeyCredential, PaymentResponse, scheduler.yield, location.assign, CSS.highlights, or navigator.serial.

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
