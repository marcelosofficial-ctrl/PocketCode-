# STATE: PocketCode

Updated: 2026-12-27 after U872–U879. Current facts; see INDEX.md and CHECKPOINT.md.

## Current queue

T1–T9 model-only derivations are complete. Latest: U872 window.top `06bc3ad3264df0f0174cc71559e6edcd5965a570`; U873 querySelectorAll `1855582b13ade05737c7155bb5a4a975ac007f9a`; U874 getElementById `85250df93606de8b66158c7aa0e1e553e33dec3f`; U875 classList `a48859e4284b7819b5deb1992936b028137320d6`; U876 dataset `d4e438aa69d790809fa02440d6abb0f6b5d7c256`; U877 closest `c9bf8d4abac2777805272e292187205b0528fef3`; U878 removeEventListener `31b7549216237b1e026cffca51af6ff9db66f672`; U879 focus `a6124e63cec60df801bf1cac60e10e944c181d51`. Prior batches U694–U871 remain valid. No checker, test, preview, or SECURITY edits. Tests/CI NOT RUN. M872-01 through M879-01 remain owner-gated. Issue #1 OPEN. Next: re-scan for further absent APIs not previously unitized.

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
